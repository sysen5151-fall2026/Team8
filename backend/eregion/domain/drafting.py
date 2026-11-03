"""F.5 / C.9 Prepare and Revise Resume Draft (Architecture Form, pp.12,23-27).

ICOM: input = AgentState (C.8 matching, evidence, C.12 recovered context);
control = version, template, revision instructions and endpoint policy;
output = versioned DraftPackage to F.6; mechanism = injected writer/reviser.
F.5.1 and F.5.2 preserve the existing writer; F.5.3 correlates its result.
The synchronous adapter binds a return to its invocation. Remote/asynchronous
adapters must supply ModelAnalysisResult explicitly, never infer arrival order.
"""
from __future__ import annotations

from contextvars import ContextVar
from time import monotonic
from uuid import uuid4
from typing import Callable

from pydantic import BaseModel, ConfigDict, Field
from eregion.domain.schemas import TailoredResume
from eregion.domain.workflow.state import AgentState


current_draft_request: ContextVar[DraftRequest | None] = ContextVar("draft_request", default=None)


class Contract(BaseModel):
    model_config = ConfigDict(extra="forbid")


class DraftRequest(Contract):
    request_id: str = Field(min_length=1)
    run_id: str = Field(min_length=1)
    draft_version: int = Field(ge=0)
    evidence_ids: list[str]
    required_sections: list[str] = Field(default_factory=list)


class ModelAnalysisResult(Contract):
    request_id: str
    run_id: str
    draft_version: int
    draft: TailoredResume


class DraftPackage(Contract):
    request: DraftRequest
    draft: TailoredResume
    elapsed_seconds: float | None = Field(default=None, ge=0)
    within_component_budget: bool | None


class RevisionInstructions(Contract):
    run_id: str
    target_version: int = Field(ge=0)
    content: str = Field(min_length=1)


class RecoveredWorkflowContext(Contract):
    state: AgentState
    pending_work: list[str] = Field(default_factory=list)


def accept_matching_results(state: AgentState) -> AgentState:
    """F.5.1 / CR-01: preserve matches, gaps, uncertainty and evidence IDs."""
    if state.resume_analysis is None or state.job_analysis is None or state.skill_match is None:
        raise ValueError("Complete evidence, job analysis and matching results are required.")
    return AgentState.model_validate(state.model_dump(mode="python"))


def recover_drafting_context(context: RecoveredWorkflowContext) -> RecoveredWorkflowContext:
    """F.5.1 / CR-03: use C.12's version, content and pending work unchanged."""
    return RecoveredWorkflowContext.model_validate(context.model_dump(mode="python"))


def accept_revision(state: AgentState, instructions: RevisionInstructions) -> AgentState:
    """F.5.2 / CR-04: bind user instructions to the exact current draft version."""
    if instructions.run_id != state.run_id or instructions.target_version != state.version:
        raise ValueError("Revision instructions target a different run or stale draft version.")
    if not instructions.content.strip() or state.tailored_resume is None:
        raise ValueError("Revision requires nonblank instructions and a current draft.")
    data = state.model_dump(mode="python")
    data["human_feedback"] = instructions.content
    return AgentState.model_validate(data)


def prepare_request(state: AgentState, required_sections=()) -> DraftRequest:
    """F.5.3 / CR-05: unique correlation ID and explicit source draft version."""
    accept_matching_results(state)
    return DraftRequest(request_id=str(uuid4()), run_id=state.run_id,
        draft_version=state.version, required_sections=list(required_sections),
        evidence_ids=[item.evidence_id for item in state.resume_analysis.evidence])


def integrate_model_result(request: DraftRequest, result: ModelAnalysisResult,
                           *, elapsed_seconds: float | None = None) -> DraftPackage:
    """F.5.3 / CR-02,06,07,09: correlate before exposing the draft to F.6.

    Referential checks do not prove factual support: F.6 must still verify claims.
    Budget is measured from complete C.9 input acceptance, including model wait.
    """
    if (result.request_id, result.run_id, result.draft_version) != (
            request.request_id, request.run_id, request.draft_version):
        raise ValueError("Model result does not match its request and draft version.")
    sections = {section.section_type for section in result.draft.sections}
    if not set(request.required_sections) <= sections:
        raise ValueError("Draft is missing a section required by the selected template.")
    known = set(request.evidence_ids)
    if any(not set(claim.evidence_ids) <= known for claim in result.draft.claims()):
        raise ValueError("Draft references evidence outside the accepted matching context.")
    return DraftPackage(request=request.model_copy(deep=True),
        draft=result.draft.model_copy(deep=True), elapsed_seconds=elapsed_seconds,
        within_component_budget=None if elapsed_seconds is None else elapsed_seconds <= 90)


def execute_drafting(state: AgentState, writer: Callable, *, required_sections=(),
                     clock=monotonic) -> dict:
    """F.5.1 -> F.5.3, or F.5.2 -> F.5.3; used by the production workflow.

    Input state is copied so dependencies cannot mutate the persisted baseline.
    The synchronous writer's returned value belongs to this request; asynchronous
    integrations use integrate_model_result with independently supplied IDs.
    """
    started = clock()
    context = accept_matching_results(state)
    request = prepare_request(context, required_sections)
    token = current_draft_request.set(request)
    try:
        updates = writer(context)
    finally:
        current_draft_request.reset(token)
    result = ModelAnalysisResult(request_id=request.request_id, run_id=request.run_id,
        draft_version=request.draft_version, draft=updates["tailored_resume"])
    package = integrate_model_result(request, result, elapsed_seconds=clock() - started)
    return {**updates, "tailored_resume": package.draft,
            "draft_context": package.model_dump(mode="json", exclude={"draft"})}

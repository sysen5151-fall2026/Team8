"""Internal F.5 component ports; stateless calls do not approve or save a run.

The normal /runs workflow uses the same drafting module with C.12 checkpoints.
These local developer ports make the Chapter 7 internal contracts executable.
"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from eregion.domain.drafting import (
    DraftRequest, DraftPackage, ModelAnalysisResult, RevisionInstructions,
    RecoveredWorkflowContext, accept_revision, integrate_model_result,
    recover_drafting_context,
)
from eregion.domain.workflow.handlers import JobAgentStepHandler
from eregion.domain.workflow.state import AgentState

router = APIRouter(prefix="/internal/f5", tags=["C.9 Resume Drafting"])


def guarded(call):
    try:
        return call()
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc


@router.post("/draft", response_model=AgentState, openapi_extra={
    "x-function-id": "F.5.1", "x-decomposes": "F.5", "x-internal": True})
def draft(state: AgentState):
    """Initial Tailored Resume Draft: F.5.1 -> F.5.2."""
    def execute():
        updates = JobAgentStepHandler()._write_resume(state)
        return AgentState.model_validate({**state.model_dump(mode="python"), **updates})
    return guarded(execute)


class RevisionInput(BaseModel):
    state: AgentState
    instructions: RevisionInstructions


@router.post("/revise", response_model=AgentState, openapi_extra={
    "x-function-id": "F.5.2", "x-decomposes": "F.5", "x-internal": True})
def revise(body: RevisionInput):
    """Revised Resume Draft: F.5.2 -> F.5.3."""
    def execute():
        state = accept_revision(body.state, body.instructions)
        updates = JobAgentStepHandler()._revise_resume(state)
        return AgentState.model_validate({**state.model_dump(mode="python"), **updates})
    return guarded(execute)


class IntegrationInput(BaseModel):
    request: DraftRequest
    result: ModelAnalysisResult


@router.post("/integrate", response_model=DraftPackage, openapi_extra={
    "x-function-id": "F.5.3", "x-decomposes": "F.5", "x-internal": True})
def integrate(body: IntegrationInput):
    """Check independently supplied model-result correlation before F.6 handoff."""
    return guarded(lambda: integrate_model_result(body.request, body.result))


@router.post("/recover", response_model=RecoveredWorkflowContext, openapi_extra={
    "x-function-id": "F.5.1", "x-decomposes": "F.5", "x-internal": True})
def recover(body: RecoveredWorkflowContext):
    """C.12 -> C.9 recovered context, including pending work."""
    return recover_drafting_context(body)

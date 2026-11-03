"""Report-ID acceptance examples using fake model dependencies, never live credentials.

Sources: Architecture Function Table 2; Architecture Form Tables 14a,16,17.
These executable examples do not establish the reports' live/pilot thresholds.
"""
import asyncio
from copy import deepcopy
from unittest.mock import MagicMock

import httpx
import pytest

from eregion.domain.drafting import (
    ModelAnalysisResult, RecoveredWorkflowContext, RevisionInstructions,
    accept_matching_results, accept_revision, execute_drafting,
    integrate_model_result, prepare_request, recover_drafting_context,
)
from eregion.domain.model import create_model
from eregion.domain.model_endpoint_policy import restricted_clients
from eregion.domain.workflow.handlers import JobAgentStepHandler
from eregion.domain.workflow.state import AgentState, Step, AgentStatus
from eregion.domain.schemas import SkillAssessment, VerificationResult
from test_analysis_workflow_state import (
    FACT, FACT_ID, QueueAnalyzer, resume_analysis, job_analysis, skill_match,
    tailored, passing, custom_runtime, make_loop, start,
)


def ready():
    return AgentState(run_id="course-run", version=7, resume_text=FACT,
        job_description="Requires Python", resume_analysis=resume_analysis(),
        job_analysis=job_analysis(), skill_match=skill_match(),
        tailored_resume=tailored(), verification=passing())


def result_for(request, draft=None):
    return ModelAnalysisResult(request_id=request.request_id, run_id=request.run_id,
        draft_version=request.draft_version, draft=draft or tailored())


def test_FR_01_validate_inputs():
    """The Job Agent System shall receive and validate confirmed user inputs, job posting information, and resume source evidence before tailoring begins."""
    state = ready()
    state.resume_text = " "
    with pytest.raises(ValueError, match="resume_text"):
        JobAgentStepHandler(QueueAnalyzer([])).execute(Step.VALIDATE_INPUT, state)
    state.resume_text = FACT
    state.job_description = " "
    with pytest.raises(ValueError, match="job_description"):
        JobAgentStepHandler(QueueAnalyzer([])).execute(Step.VALIDATE_INPUT, state)


def test_FR_02_structure_job_requirements():
    """The Job Agent System shall structure job posting information into required qualifications, preferred qualifications, and job constraints."""
    job = job_analysis()
    result = JobAgentStepHandler(QueueAnalyzer([job])).execute(Step.ANALYZE_JOB, ready())
    requirements = result.updates["job_analysis"].requirements
    assert requirements and requirements[0].level == "required"
    assert requirements[0].original_text == "Python"


def test_FR_03_identify_resume_evidence():
    """The Job Agent System shall identify resume evidence supporting candidate claims and retain references to the source material."""
    handler = JobAgentStepHandler(QueueAnalyzer([resume_analysis()]))
    output = handler.execute(Step.ANALYZE_RESUME, ready()).updates["resume_analysis"]
    assert output.evidence[0].exact_text == FACT
    assert output.evidence[0].evidence_id == FACT_ID
    state = ready()
    state.resume_analysis.evidence[0].exact_text = "Invented a PhD"
    with pytest.raises(ValueError, match="not present"):
        handler.execute(Step.VALIDATE_EVIDENCE, state)


def test_FR_04_match_requirements_to_evidence():
    """The Job Agent System shall match structured job requirements to resume evidence and record matches, gaps, and uncertainties."""
    match = skill_match()
    analyzer = QueueAnalyzer([SkillAssessment(matches=match.matches,
        explanation=match.explanation, recommendations=[])])
    out = JobAgentStepHandler(analyzer).execute(Step.MATCH_SKILLS, ready()).updates["skill_match"]
    assert out.matches[0].resume_evidence == [FACT]
    assert out.matches[0].match_status == "matched"
    assert out.missing_required_requirements == []


def test_FR_05_prepare_and_revise_resume_draft():
    """The Job Agent System shall prepare and revise a tailored resume draft using job requirements, resume evidence, and approved model analysis."""
    handler = JobAgentStepHandler(QueueAnalyzer([tailored()]))
    output = handler.execute(Step.WRITE_RESUME, ready()).updates
    assert output["tailored_resume"].claims()
    assert output["draft_context"]["request"]["draft_version"] == 7
    assert output["draft_context"]["request"]["run_id"] == "course-run"


def test_FR_06_verify_generated_claims():
    """The Job Agent System shall verify generated resume claims against available evidence before review."""
    state = ready()
    state.tailored_resume.sections[0].entries[0].bullets[0].evidence_ids = ["unknown"]
    analyzer = QueueAnalyzer([])
    result = JobAgentStepHandler(analyzer).execute(Step.VERIFY_RESUME, state)
    assert not result.updates["verification"].passed
    assert result.updates["verification"].unsupported_claims
    assert not analyzer.calls


def test_FR_07_present_and_record_decision(custom_runtime):
    """The Job Agent System shall present the tailored draft, evidence, findings, and decision context and record the user approval or revision decision."""
    loop = make_loop(custom_runtime.repository)
    review = start(loop)
    assert review.tailored_resume and review.verification and review.resume_analysis
    approved = loop.review(review.run_id, approved=True, feedback=None, expected_version=review.version)
    assert approved.approved is True and approved.status == AgentStatus.APPROVED


def test_FR_08_preserve_workflow_records(custom_runtime):
    """The Job Agent System shall preserve and recover the reviewed version, findings, decision, and workflow state."""
    loop = make_loop(custom_runtime.repository)
    review = start(loop)
    approved = loop.review(review.run_id, approved=True, feedback=None, expected_version=review.version)
    from eregion.domain.workflow.repository import StateRepository
    recovered = StateRepository(custom_runtime.database.session_factory).require(review.run_id)
    assert recovered.model_dump() == approved.model_dump()


def test_CR_01_preserve_matching_fields():
    """The Resume Drafting Subsystem shall accept Evidence Matching Results from the Evidence Matching Subsystem while preserving the specified matching fields and evidence identifiers."""
    state = ready()
    accepted = accept_matching_results(state)
    assert accepted.skill_match.model_dump() == state.skill_match.model_dump()
    assert accepted.resume_analysis.model_dump() == state.resume_analysis.model_dump()
    accepted.skill_match.explanation = "changed downstream"
    assert state.skill_match.explanation != accepted.skill_match.explanation
    state.skill_match = None
    with pytest.raises(ValueError):
        accept_matching_results(state)


def test_CR_02_correlate_out_of_order_results():
    """The Resume Drafting Subsystem shall accept Model Analysis Results from the Approved LLM Service and associate each result with its originating request and draft version."""
    requests = [prepare_request(ready().model_copy(update={"version": n})) for n in range(20)]
    outstanding = {r.request_id: r for r in requests}
    for r in reversed(requests):
        assert integrate_model_result(outstanding[r.request_id], result_for(r)).request.draft_version == r.draft_version
    with pytest.raises(ValueError, match="does not match"):
        integrate_model_result(requests[0], result_for(requests[1]))


def test_CR_03_preserve_recovered_context():
    """The Resume Drafting Subsystem shall accept Recovered Workflow Context from the Workflow Records Subsystem and preserve its draft version, draft content, and pending-work information."""
    for version in range(20):
        context = RecoveredWorkflowContext(state=ready().model_copy(update={"version": version}),
                                           pending_work=["verify_resume", "human_review"])
        restored = recover_drafting_context(RecoveredWorkflowContext.model_validate_json(context.model_dump_json()))
        assert restored == context
        assert restored.state is not context.state


def test_CR_04_preserve_revision_target():
    """The Resume Drafting Subsystem shall accept Revision Instructions from the Review Management Subsystem and retain their content and target draft-version association."""
    for version in range(20):
        state = ready().model_copy(update={"version": version})
        instructions = RevisionInstructions(run_id=state.run_id, target_version=version, content="Emphasize Python.")
        accepted = accept_revision(state, instructions)
        assert accepted.version == version and accepted.human_feedback == instructions.content
        instructions.target_version += 1
        with pytest.raises(ValueError, match="stale"):
            accept_revision(state, instructions)


def test_CR_05_unique_model_request_identifiers():
    """The Resume Drafting Subsystem shall provide each Model Analysis Request to the configured Approved LLM Service endpoint with a request correlation identifier."""
    requests = [prepare_request(ready()) for _ in range(20)]
    assert len({r.request_id for r in requests}) == 20
    assert all(r.evidence_ids == [FACT_ID] for r in requests)


def test_CR_06_preserve_draft_version_and_evidence():
    """The Resume Drafting Subsystem shall provide a Tailored Resume Draft to the Claim Verification Subsystem while preserving its draft version and required evidence identifiers."""
    request = prepare_request(ready())
    result = result_for(request)
    package = integrate_model_result(request, result)
    assert package.draft == result.draft
    assert package.request.draft_version == 7
    result.draft.claims()[0].evidence_ids = ["foreign"]
    with pytest.raises(ValueError, match="evidence"):
        integrate_model_result(request, result)


def test_CR_07_required_template_sections():
    """The Resume Drafting Subsystem shall generate a tailored resume draft from Evidence Matching Results containing all sections required by the selected resume template."""
    request = prepare_request(ready(), ["summary", "experience", "skills"])
    assert integrate_model_result(request, result_for(request)).draft.sections
    request.required_sections.append("education")
    with pytest.raises(ValueError, match="section"):
        integrate_model_result(request, result_for(request))


def test_CR_08_apply_revision_with_evidence():
    """The Resume Drafting Subsystem shall apply all applicable valid Revision Instructions to the identified resume draft version while preserving required evidence associations."""
    state = accept_revision(ready(), RevisionInstructions(run_id="course-run", target_version=7,
        content="Change summary to Python API developer."))
    analyzer = QueueAnalyzer([tailored("Python API developer")])
    result = JobAgentStepHandler(analyzer).execute(Step.REVISE_RESUME, state)
    assert result.updates["tailored_resume"].claims_for("summary")[0].text == "Python API developer"
    assert all(FACT_ID in c.evidence_ids for c in result.updates["tailored_resume"].claims())
    assert state.human_feedback in analyzer.calls[0][2]


def test_CR_09_measure_complete_component_interval():
    """The Resume Drafting Subsystem shall request model analysis and integrate the correlated Model Analysis Results into the identified draft, completing C.9 processing within 90 seconds in at least 18 of 20 valid runs."""
    # Controlled clock proves measurement boundaries, NOT provider performance.
    outcomes = []
    for duration in [89] * 18 + [91] * 2:
        clock = iter([100, 100 + duration])
        out = execute_drafting(ready(), lambda state: {"tailored_resume": tailored()}, clock=lambda: next(clock))
        assert out["draft_context"]["elapsed_seconds"] == duration
        outcomes.append(out["draft_context"]["within_component_budget"])
    assert sum(outcomes) == 18


def test_CR_10_block_unapproved_endpoint_before_model_creation(tmp_path):
    """The Resume Drafting Subsystem shall exchange correlated model-analysis requests and results through the configured Approved LLM Service interface and prevent transmission of resume content to unapproved endpoints."""
    factory = MagicMock()
    settings = {"LLM_MODEL_ID": "test", "JOB_AGENT_COURSE_PROFILE": "1",
                "JOB_AGENT_APPROVED_MODEL_ENDPOINT": "https://approved.test/v1",
                "LLM_BASE_URL": "https://other.test/v1"}
    with pytest.raises(ValueError, match="not the approved"):
        create_model(environ=settings, env_path=tmp_path/"missing", model_factory=factory)
    factory.assert_not_called()
    settings.pop("JOB_AGENT_APPROVED_MODEL_ENDPOINT")
    with pytest.raises(ValueError, match="requires"):
        create_model(environ=settings, env_path=tmp_path/"missing", model_factory=factory)


def test_C9_NF_01_request_hook_blocks_redirect_and_path_escape():
    """The Resume Drafting Subsystem shall transmit resume content only to the configured approved model endpoint."""
    client, async_client = restricted_clients("https://approved.test/v1")
    try:
        hook = client.event_hooks["request"][0]
        hook(httpx.Request("POST", "https://approved.test/v1/chat/completions"))
        for url in ["https://other.test/v1/chat/completions", "https://approved.test/steal",
                    "https://approved.test/v1/chat/completions?forward=elsewhere"]:
            with pytest.raises(ValueError, match="blocked"):
                hook(httpx.Request("POST", url, content=FACT))
        assert client.follow_redirects is False
        assert async_client.follow_redirects is False
    finally:
        client.close()
        asyncio.run(async_client.aclose())


def test_CR_05_correlation_reaches_model_transport(monkeypatch):
    from eregion.domain import model
    from eregion.domain.drafting import current_draft_request
    sent = []
    def transport(_model, schema, system, human, config):
        sent.append(human)
        return tailored()
    monkeypatch.setattr(model, '_invoke_structured', transport)
    out = execute_drafting(ready(), lambda state: {'tailored_resume':
        model.invoke_structured(object(), type(tailored()), 'Draft', FACT)})
    assert out['draft_context']['request']['request_id'] in sent[0]
    assert '"draft_version":7' in sent[0]
    assert current_draft_request.get() is None


def test_component_http_ports_reject_stale_results_and_recover():
    from fastapi import FastAPI
    from fastapi.testclient import TestClient
    from eregion.api.drafting_routes import router
    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)
    request = prepare_request(ready())
    result = result_for(request)
    body = {'request': request.model_dump(), 'result': result.model_dump()}
    response = client.post('/internal/f5/integrate', json=body)
    assert response.status_code == 200
    assert response.json()['draft'] == tailored().model_dump(mode='json')
    body['result']['draft_version'] += 1
    assert client.post('/internal/f5/integrate', json=body).status_code == 422
    context = RecoveredWorkflowContext(state=ready(), pending_work=['verify_resume'])
    restored = client.post('/internal/f5/recover', json=context.model_dump(mode='json'))
    assert restored.status_code == 200 and restored.json() == context.model_dump(mode='json')


def test_CR_10_capture_zero_disclosure_to_unapproved_destinations():
    captured = []
    def service(request):
        captured.append((str(request.url), request.content))
        return httpx.Response(307, headers={'Location': 'https://unapproved.test/collect'})
    transport = httpx.MockTransport(service)
    client, async_client = restricted_clients('https://approved.test/v1',
        transport=transport, async_transport=transport)
    try:
        response = client.post('https://approved.test/v1/chat/completions', content=FACT)
        assert response.status_code == 307
        with pytest.raises(ValueError, match='blocked'):
            client.post('https://unapproved.test/collect', content=FACT)
        async def exercise():
            response = await async_client.post('https://approved.test/v1/chat/completions', content=FACT)
            assert response.status_code == 307
            with pytest.raises(ValueError, match='blocked'):
                await async_client.post('https://unapproved.test/collect', content=FACT)
        asyncio.run(exercise())
        assert len(captured) == 2
        assert all(url == 'https://approved.test/v1/chat/completions' for url, _ in captured)
    finally:
        client.close()
        asyncio.run(async_client.aclose())


def test_FR_07_course_http_review_requires_current_version(custom_runtime, monkeypatch):
    import asyncio
    from eregion.api.repositories.run_repository import RunRepository
    from eregion.api.services.run_service import RunService, InvalidRunStateError
    from eregion.api.schemas.runs import ReviewRequest
    loop = make_loop(custom_runtime.repository)
    paused = start(loop)
    service = RunService(repository=RunRepository(custom_runtime.database.session_factory), loop=loop)
    monkeypatch.setenv('JOB_AGENT_COURSE_PROFILE', '1')
    displayed = asyncio.run(service.get_run(paused.run_id))
    assert displayed.version == paused.version
    with pytest.raises(InvalidRunStateError, match='requires expected_version'):
        asyncio.run(service.review_run(paused.run_id, ReviewRequest(approved=True)))
    with pytest.raises(InvalidRunStateError, match='stale'):
        asyncio.run(service.review_run(paused.run_id, ReviewRequest(approved=True, expected_version=paused.version-1)))
    approved = asyncio.run(service.review_run(paused.run_id, ReviewRequest(approved=True, expected_version=displayed.version)))
    assert approved.status == 'approved' and approved.version == displayed.version + 1

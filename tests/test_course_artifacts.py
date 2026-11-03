"""Course artifacts are verifiable contracts, not handwritten claims."""
import ast
from pathlib import Path
import yaml

ROOT=Path(__file__).resolve().parents[1]


def test_generated_contract_and_route_table_match_application():
    from scripts.course_artifacts import artifacts
    for path, content in artifacts().items():
        assert (ROOT/path).read_text() == content, f'Regenerate {path}'


def test_every_functional_and_component_requirement_has_a_named_test_and_trace():
    tests=ast.parse((ROOT/'tests/test_functional_requirements.py').read_text())
    names={n.name:ast.get_docstring(n) for n in tests.body if isinstance(n,ast.FunctionDef)}
    trace=(ROOT/'docs/traceability.md').read_text()
    for kind, count in [('FR',8),('CR',10)]:
        for number in range(1,count+1):
            candidates=[name for name in names if name.startswith(f'test_{kind}_{number:02}_')]
            assert candidates and any(names[name] and ' shall ' in names[name] for name in candidates)
            assert f'{kind}-{number:02}' in trace
            assert any(name in trace for name in candidates)


def test_contract_internal_flows_have_function_allocations():
    spec=yaml.safe_load((ROOT/'contracts/api-v1.yaml').read_text())
    assert set(spec['paths']) == {'/internal/f5/'+p for p in ['draft','revise','integrate','recover']}
    for path,operations in spec['paths'].items():
        operation=operations['post']
        assert operation['x-decomposes']=='F.5' and operation['x-internal'] is True
        assert operation['x-function-id'] in {'F.5.1','F.5.2','F.5.3'}
        assert 'requestBody' in operation and '200' in operation['responses']

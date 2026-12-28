import httpx
import pytest

URL = "http://127.0.0.1:8000"


def _server_up() -> bool:
    try:
        return httpx.get(f"{URL}/health", timeout=3).status_code == 200
    except httpx.HTTPError:
        return False


pytestmark = pytest.mark.skipif(not _server_up(), reason="API server not running on 127.0.0.1:8000")


def test_derivative_is_computed_by_sympy():
    r = httpx.post(
        f"{URL}/inference/reason",
        json={"prompt": "Differentiate f(x) = 3x^2 + 2x", "step_by_step": True, "include_programming": False},
        timeout=30,
    )
    body = r.json()
    assert r.status_code == 200
    assert body["final_answer"] == "6*x + 2"
    assert body["verification"]["status"] == "computed"
    assert body["verification"]["llm_used"] is False


def test_ambiguous_derivative_is_refused():
    r = httpx.post(
        f"{URL}/inference/reason",
        json={"prompt": "Differentiate f(x) 3x^2", "step_by_step": True, "include_programming": False},
        timeout=30,
    )
    body = r.json()
    assert r.status_code == 200
    assert body["status"] == "unverified"
    assert body["final_answer"] is None
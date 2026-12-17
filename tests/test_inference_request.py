from inference_request import build_math_payload

PAYLOAD = build_math_payload("Differentiate 3x^2", model="m", num_predict=100,
                             num_ctx=512, seed=1, temperature=0.0, think=True)


def test_no_example_answer_in_system_prompt():
    assert '"final_answer": "5"' not in PAYLOAD["system"]
    assert "a^2 + b^2" not in PAYLOAD["system"]


def test_schema_is_sent_as_format():
    fmt = PAYLOAD["format"]
    assert fmt["type"] == "object"
    assert set(fmt["required"]) == {"reasoning_steps", "core_formula", "final_answer"}


def test_settings_are_passed_through():
    assert PAYLOAD["think"] is True
    assert PAYLOAD["stream"] is False
    assert PAYLOAD["options"] == {"temperature": 0.0, "seed": 1, "num_predict": 100, "num_ctx": 512}

import pytest

from inference_errors import (InferenceError, InvalidModelOutput, ModelTimeout,
                              ModelUnreachable, TruncatedOutput)

ALL = [ModelUnreachable, ModelTimeout, TruncatedOutput, InvalidModelOutput]


@pytest.mark.parametrize("cls", ALL)
def test_error_has_message_and_code(cls):
    err = cls("internal detail")
    assert isinstance(err, InferenceError)
    assert err.user_message.strip()
    assert err.code.strip()
    assert "ollama" not in err.user_message.lower() or cls is ModelUnreachable


def test_codes_are_unique():
    assert len({c.code for c in ALL}) == len(ALL)

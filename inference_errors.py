class InferenceError(Exception):
    """Base class: every failure is a distinct, labelled outcome."""

    code = "inference_error"
    user_message = "Something went wrong while generating the answer."


class ModelUnreachable(InferenceError):
    code = "model_unreachable"
    user_message = "Can't reach the local model. Is Ollama running? Try `ollama serve`."


class ModelTimeout(InferenceError):
    code = "model_timeout"
    user_message = "The model took too long. Try a shorter question."


class TruncatedOutput(InferenceError):
    code = "truncated_output"
    user_message = "The answer was cut off. Try again or ask in smaller steps."


class InvalidModelOutput(InferenceError):
    code = "invalid_output"
    user_message = "The model's answer couldn't be read. Retrying may help."

"""Pure construction of the Ollama /api/generate payload, testable without a server."""

KEYS = ("reasoning_steps", "core_formula", "final_answer")

SCHEMA = {
    "type": "object",
    "properties": {k: {"type": "string"} for k in KEYS},
    "required": list(KEYS),
}

SYSTEM = (
    "You solve math problems. Reply with a JSON object with exactly three string fields: "
    "reasoning_steps (the working, step by step), core_formula (the main formula used), "
    "final_answer (only the final result, with units if the problem has them). "
    "Work out the answer for the question you are given. Do not reuse values from these instructions."
)


def build_math_payload(prompt: str, *, model: str, num_predict: int, num_ctx: int,
                       seed: int, temperature: float, think: bool, context: str = "") -> dict:
    full_prompt = f"Context:\n{context}\n\nQuestion: {prompt}" if context else prompt
    return {
        "model": model,
        "prompt": full_prompt,
        "system": SYSTEM,
        "stream": False,
        "think": think,
        "format": SCHEMA,
        "options": {"temperature": temperature, "seed": seed,
                    "num_predict": num_predict, "num_ctx": num_ctx},
    }

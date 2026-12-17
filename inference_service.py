import httpx
import json
import time
from typing import Optional, Dict, Any
from config import settings
from schemas import InferenceRequest, InferenceResponse
from inference_parsing import parse_math_response
from inference_request import build_math_payload
from inference_errors import InvalidModelOutput, ModelTimeout, ModelUnreachable, InferenceError
import logging

logger = logging.getLogger("omnimath.inference")

class InferenceService:
    def __init__(self, base_url: str = settings.ollama_base_url):
        self.base_url = base_url

    async def generate_math_reasoning(self, request: InferenceRequest, context: str = "") -> InferenceResponse:
        """Ask the model, parse strictly, and raise a typed InferenceError on any failure."""
        model = request.model or settings.default_model
        payload = build_math_payload(
            request.prompt, model=model, context=context,
            num_predict=settings.ollama_num_predict, num_ctx=settings.ollama_num_ctx,
            seed=settings.ollama_seed, temperature=settings.ollama_temperature,
            think=settings.ollama_think,
        )
        start = time.perf_counter()
        try:
            async with httpx.AsyncClient(timeout=settings.ollama_timeout_s) as client:
                response = await client.post(f"{self.base_url}/api/generate", json=payload)
                response.raise_for_status()
                result = response.json()
        except httpx.TimeoutException as exc:
            raise ModelTimeout(str(exc)) from exc
        except httpx.HTTPError as exc:
            raise ModelUnreachable(str(exc)) from exc
        except ValueError as exc:
            raise InvalidModelOutput(f"Ollama reply was not JSON: {exc}") from exc

        parsed = parse_math_response(result)
        return InferenceResponse(
            reasoning_steps=parsed["reasoning_steps"],
            core_formula=parsed["core_formula"],
            final_answer=parsed["final_answer"],
            model_used=model,
            generation_time=time.perf_counter() - start,
        )

    async def generate_code_reasoning(self, prompt: str, language: str = "python", context: str = "") -> Dict[str, Any]:
        """
        Communicates with local Ollama instance (deepseek-r1:1.5b) to generate code and explanation
        grounded in the retrieved RAG context.
        """
        model = settings.default_model
        system_prompt = (
            f"You are an expert programming assistant specializing in {language}. "
            "Write clean, working, idiomatic code. "
            "Enclose your code inside a markdown code block (e.g. ```python ... ```) with a brief explanation."
        )

        full_prompt = prompt
        if context:
            full_prompt = f"Reference Context from Local Knowledge Base:\n{context}\n\nTask:\n{prompt}"

        payload = {
            "model": model,
            "prompt": full_prompt,
            "system": system_prompt,
            "stream": False
        }

        try:
            async with httpx.AsyncClient(timeout=40.0) as client:
                response = await client.post(f"{self.base_url}/api/generate", json=payload)
                response.raise_for_status()
                raw_text = response.json().get("response", "").strip()

                code_snippet = ""
                if "```" in raw_text:
                    parts = raw_text.split("```")
                    if len(parts) >= 3:
                        lines = parts[1].strip().splitlines()
                        if lines and lines[0].lower() in ["python", "py", "javascript", "js", "ts"]:
                            code_snippet = "\n".join(lines[1:]).strip()
                        else:
                            code_snippet = parts[1].strip()

                explanation = raw_text.split("```")[0].strip() if code_snippet else raw_text

                return {
                    "code": code_snippet or raw_text,
                    "explanation": explanation or "Generated code example.",
                    "language": language
                }
        except Exception as e:
            logger.warning(f"Ollama code generation fallback: {e}")
            return {
                "code": "",
                "explanation": f"Context retrieved: {context[:300]}",
                "language": language
            }

inference_service = InferenceService()

# OmniMath-Local

Local-first backend and CLI for math and programming questions. FastAPI API,
Ollama (deepseek-r1:1.5b, Q4_K_M) for model calls, ChromaDB retrieval
(all-MiniLM-L6-v2), SymPy for math, and syntax/lint checks for code.
Developed on an RTX 3050 (4 GB), Windows.

> **Status: work in progress.** No accuracy, latency or memory figures are
> published yet. They will be added to `docs/results.md` once an evaluation
> harness produces them.

## What works today
- **Derivatives and polynomial equations in one unknown** are computed with
  SymPy. Equation roots are checked by substitution. Responses carry
  `status: computed` and `llm_used: false`.
- **Input guard:** ambiguous or non-math input (English words, undefined
  functions, more than one variable) is refused with a reason instead of being
  guessed. See `math_input.py` and `tests/test_math_input.py`.
- **Strict model-output parsing:** `inference_parsing.py` and
  `inference_errors.py` turn an Ollama reply into a validated result or a typed
  error (truncated, invalid, missing field). Tested offline against recorded
  model responses in `tests/fixtures/`.
- **Programming questions:** retrieval over a local ChromaDB index, code
  generation via Ollama (can be slow and fall back to retrieved text, see
  limitations), and Python syntax (`ast`) plus Ruff lint checks.
- **CLI** (`chat.py`): `/setlang`, `/explain`, `/example`, free-form math.

## Current limitations
- The language model is **not** used on the math route yet. The strict parser
  exists but is not wired into `/inference/reason`.
- `/explain` for common concepts returns curated text, not model output.
- Code checks cover syntax and lint only. They do not prove the code is correct.
- Code generation has no token cap and can exceed the 40 s server timeout, in
  which case the answer falls back to retrieved text.
- Only `tests/test_math_input.py` and `tests/test_inference_parsing.py` are
  known to catch regressions. The rest of the suite is being rebuilt, and some
  files need a running server.
- No pinned requirements file, no CI and no Docker image yet.
- The API binds to all interfaces. Run it only on a trusted network.
- No project licence file yet.

## Run (development)
    ollama pull deepseek-r1:1.5b
    python main.py      # API on port 8000
    python chat.py      # CLI

On Windows, use `127.0.0.1` instead of `localhost` for local URLs. In
measurements on the development machine, `localhost` added about 2 s per
request.

## Tests (offline, no GPU)
    python -m pytest tests/test_math_input.py tests/test_inference_parsing.py tests/test_inference_errors.py tests/test_inference_request.py tests/test_language_detect.py tests/test_no_localhost.py -q

## Architecture
```mermaid
flowchart LR
    CLI[chat.py / HTTP client] --> API["FastAPI /inference/reason"]
    API -->|math| G[math_input guard] --> S["solution_service (SymPy)"]
    API -->|code| V[(ChromaDB)] --> O[Ollama] --> C["syntax + Ruff checks"]
    API -->|concept| P[programming_solution_service]
```

## Data and licences
Textbook text and the vector index are **not** distributed with this repository.
They are built locally from the original downloads.
- Calculus Volume 1, Algebra and Trigonometry 2e, Introductory Statistics 2e:
  OpenStax, Rice University, CC BY 4.0.
  - Calculus Volume 1: Senior Contributing Authors: Edwin “Jed” Herman, Gilbert Strang. Source: https://openstax.org/details/books/calculus-volume-1
  - Algebra and Trigonometry 2e: Senior / Lead Author: Jay Abramson. Source: https://openstax.org/details/books/algebra-and-trigonometry-2e
  - Introductory Statistics 2e: Senior Contributing Authors: Barbara Illowsky, Susan Dean. Source: https://openstax.org/details/books/introductory-statistics-2e
- Principles of Data Science: OpenStax, Rice University, CC BY-NC-SA 4.0.
  Senior Contributing Authors: Dr. Shaun V. Ault, Dr. Soohyun Nam Liao, Larry Musolino. Source: https://openstax.org/details/books/principles-data-science. Non-commercial use only.
- Code and task examples:
  - TheAlgorithms/Python: MIT License (confirmed in LICENSE.md).
  - faif/python-patterns: licence: to verify (no LICENSE file present in upstream repository).
  - Code Alpaca: licence: to verify (repo code Apache-2.0; the dataset's terms are unclear, treat as non-commercial).
- Embedding model all-MiniLM-L6-v2: Apache-2.0 (confirmed in Hugging Face model card).
- deepseek-r1: MIT (as reported by `ollama show`).
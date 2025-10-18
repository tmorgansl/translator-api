# Translation API

[![CI](https://github.com/tmorgansl/translator-api/actions/workflows/ci.yml/badge.svg)](https://github.com/tmorgansl/translator-api/actions/workflows/ci.yml)

A lightweight, FastAPI-based translation service demonstrating a small, testable design for language-translation adapters. Currently it supports a translation of English to Spanish using an [OPUS-MT Model](https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-es).

## Quick start (local development)

### VSCode + Devcontainers

The easiest setup is using the [dev container extension](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers). This will install the dependencies for you automatically, and then you can use the `Python Debugger: FastAPI` launch configuration to execute the debugger

### Docker — build and run (port 8080)

Build the image:
```bash
docker build -t translator-api:latest .
```

Run the container exposing port 8080:
```bash
docker run --rm -p 8080:8080 translator-api:latest
```

### Manual Setup

Tested as functional on Python 3.11 and 3.12 on Debian GNU/Linux 11 (bullseye).

1. Install the uv CLI (one-time):
```bash
python -m pip install --upgrade pip
python -m pip install uv
```

2. Install project dependencies into the managed environment:

```bash
uv sync --dev
```

3. Run the app with autoreload (inside uv-managed env):

> **Note:** Ensure you are in the project root directory and that `app/main.py` exists with a FastAPI `app` object.
```bash
   uv run uvicorn app.main:app --reload --port 8080
```

## Making requests to the endpoint

Endpoint: POST /v1/translate/

Request JSON shape:
```json
{
  "text": "Text to translate",
  "source_language_code": "en",
  "target_language_code": "es"
}
```

Example:

- curl
```bash
curl -X 'POST' \
  'http://127.0.0.1:8080/v1/translate/' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
  "text": "Hello world!",
  "source_language_code": "en",
  "target_language_code": "es"
}'
```

Response:

```json
{
  "original_text": "Hello world!",
  "translated_text": "¡Hola mundo!",
  "target_language_code": "es"
}
```

## File structure
```
/workspaces/translator-api
├── app
│   ├── __init__.py
│   ├── main.py                    # FastAPI app entrypoint
│   ├── translate
│   │   ├── __init__.py
│   │   ├── api.py                 # HTTP endpoints + DI wiring
│   │   ├── domain_types.py        # Pydantic models, ModelKey, Translator protocol
│   │   ├── models.py              # in-memory model_store (ModelKey -> Translator)
│   │   └── en_es
│   │       ├── __init__.py        # EnglishToSpanishTranslator implementation
│   │       └── test
│   │           └── test_en_es.py  # tests for en_es translator
│   └── test
│       └── test_api.py            # API tests using TestClient
├── tests
│   └── test_en_es_translator_integration.py  # optional integration test (real model)
├── uv.lock                         # dependency lockfile for `uv` (workspace)
└── README.md                       # this file
```

## Design philosophy

- Small, composable pieces:
  - domain_types.py defines domain Pydantic models (TranslationRequest, TranslationResponse), a ModelKey and a Translator Protocol. This keeps the domain contract explicit and easy to test.
  - Translators implement the Translator protocol and are swappable. model_store maps ModelKey -> Translator so endpoints stay generic.

- Dependency injection:
  - API endpoints obtain translator instances via FastAPI Depends. This keeps endpoint logic minimal and makes testing easier by swapping dependencies.

- Async-friendly adapter:
  - Translator implementations may be CPU-bound or sync. The public `translate(...)` on translators is async and offloads heavy work with run_in_executor where required so the FastAPI app stays responsive.

## Known issues and limitations

- Token truncation and long inputs
  - The model has hard token limits. Large inputs can be cut off by generation limits. Current code logs a warning when output hits the configured token budget, but translations can still be truncated.
  - Currently there is no support for chunking using e.g. spacy or ntlk which would help mitigate this issue

- Global mutable model_store
  - model_store is an in-memory global dict. This is simple but not safe for scaling, mutation or complex lifecycle management. Consider:
    - making it immutable after app startup,
    - lazy-loading translators,
    - replacing with a registry service or dependency-injected factory.

- Limited language support
  - Only en->es translator is registered. Adding more translators requires creating ModelKey-compatible translators and registering them in models.py.
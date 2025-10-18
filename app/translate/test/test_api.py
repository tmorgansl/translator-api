import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from app.translate.api import router

app = FastAPI()
app.include_router(router, prefix="/translate")
client = TestClient(app)


def test__translate_en_to_es__returns_200():
    payload = {
        "text": "any text",
        "source_language_code": "en",
        "target_language_code": "es",
    }
    resp = client.post("/translate/", json=payload)
    assert resp.status_code == 200


@pytest.mark.parametrize(
    "source,target",
    [
        ("en", "en"),
        ("es", "en"),
        ("es", "es"),
        ("fr", "en"),
        ("not_a_language", "es"),
        ("en", "not_a_language"),
    ],
)
def test__other_language_combinations__return_422(source, target):
    payload = {
        "text": "irrelevant",
        "source_language_code": source,
        "target_language_code": target,
    }
    resp = client.post("/translate/", json=payload)
    assert resp.status_code == 422

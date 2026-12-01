from time import monotonic, sleep

import requests

from tools.contracts import (
    MODELS,
    generation_input,
    json_array,
    normalize_task,
    task_reference,
)

API = "https://api.acedata.cloud"


class TripoError(RuntimeError):
    pass


class TripoClient:
    def __init__(self, credential: object) -> None:
        if not isinstance(credential, str):
            raise TypeError("Enter an Ace Data Cloud API key.")
        token = credential.strip()
        if token.lower().startswith("bearer "):
            token = token[7:].strip()
        if (
            not token
            or token.lower() == "bearer"
            or any(ord(char) < 33 or ord(char) > 126 for char in token)
        ):
            raise ValueError("Enter an Ace Data Cloud API key.")
        self.headers = {
            "Authorization": f"Bearer {token}",
            "Accept": "application/json",
        }

    def _request(self, method: str, path: str, **kwargs) -> dict:
        try:
            response = requests.request(
                method,
                API + path,
                headers=self.headers,
                timeout=(4, 15),
                allow_redirects=False,
                **kwargs,
            )
        except requests.RequestException:
            raise TripoError(
                "The request could not be confirmed. Check the original request record."
            ) from None
        if response.status_code == 429:
            raise TripoError(
                "Tripo rate limit reached. Check the original task before submitting another generation."
            )
        if response.status_code in {401, 403}:
            raise TripoError(
                "The Ace Data Cloud API key was rejected. Check its access."
            )
        if response.status_code != 200:
            raise TripoError(
                f"Ace Data Cloud returned HTTP {response.status_code}. Check the original request record."
            )
        try:
            payload = response.json()
        except ValueError:
            raise TripoError("Ace Data Cloud returned invalid JSON.") from None
        if not isinstance(payload, dict):
            raise TripoError("Ace Data Cloud returned an unexpected response.")
        return payload

    def validate(self) -> None:
        if not isinstance(self._request("GET", "/v1/models").get("data"), list):
            raise TripoError("The API key could not read the model catalog.")

    def generate(self, mode: str, value: object, model: str, texture: str) -> str:
        if model not in MODELS or texture not in ("none", "standard"):
            raise ValueError("Choose a supported Tripo model and texture mode.")
        body = {
            "action": "generate",
            "async": True,
            "model": model,
            "texture": texture,
            **generation_input(mode, value),
        }
        payload = self._request("POST", "/tripo/generations", json=body)
        if payload.get("success") is False:
            raise TripoError(
                "Tripo rejected the generation. Check the original request record."
            )
        return task_reference(payload.get("task_id"), "id")

    def get_task(self, lookup: str, value: object, wait: str = "0") -> dict:
        if wait not in ("0", "10", "20", "30"):
            raise ValueError("Choose a supported task wait time.")
        reference = task_reference(value, lookup)
        deadline = monotonic() + int(wait)
        while True:
            payload = self._request(
                "POST", "/tripo/tasks", json={"action": "retrieve", lookup: reference}
            )
            result = normalize_task(payload, lookup, reference)
            if (
                result["status"] in {"completed", "failed"}
                or monotonic() + 2 > deadline
            ):
                return result
            sleep(2)

    def get_tasks(self, lookup: str, values: object) -> list[dict]:
        original = [
            task_reference(value, lookup)
            for value in json_array(values, 1, 100, "original references")
        ]
        unique = list(dict.fromkeys(original))
        payload = self._request(
            "POST",
            "/tripo/tasks",
            json={"action": "retrieve_batch", f"{lookup}s": unique},
        )
        items = payload.get("items")
        if not isinstance(items, list) or len(items) != len(unique):
            raise TripoError(
                "The returned batch did not match the submitted references."
            )
        by_reference = {
            ref: normalize_task(value, lookup, ref)
            for ref, value in zip(unique, items, strict=True)
        }
        return [by_reference[ref] for ref in original]

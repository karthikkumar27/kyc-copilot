# Streamlit views

Obtain the session's API client through `get_client()` in [deps.py](deps.py). It picks up the current identity on each rerun and supplies the test override when present. Keep HTTP requests, headers, response decoding and API errors in [api_client.py](api_client.py). Readiness uses the separate `deps.readiness()` helper.

In the [Ask view](views/ask.py), display the API's fixed `agent_notice` first when present. Show the escalation and insufficient-context badges from their respective response flags. Keep the answer and suggested reply as plain text. The backend owns disclosure and authorization, including when a role-specific control is hidden in the UI.

Run `pytest ui/tests -q` from the repository root after installing `ui/requirements-dev.txt`. Use `FakeClient` and `start()` in [tests/fakes.py](tests/fakes.py) to inject results and inspect calls. The [Ask page tests](tests/test_ask_page.py) exercise result rendering.

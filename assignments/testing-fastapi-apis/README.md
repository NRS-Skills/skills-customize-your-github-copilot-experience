# 📘 Assignment: Testing FastAPI APIs with pytest

## 🎯 Objective

Write automated tests for a FastAPI task API using pytest and FastAPI's `TestClient`. Practice checking successful responses, request data, and error cases without running a web server.

## 📝 Tasks

### 🛠️ Set Up the Test Client

#### Description

Install the required packages and use the provided API and test starter files to configure a pytest client.

#### Requirements

Completed test suite should:

- Install `fastapi`, `pytest`, and `httpx`.
- Import the FastAPI application from `app.py`.
- Create a `TestClient` fixture for making requests.
- Run the provided empty-list smoke test with `pytest`.

### 🛠️ Test Task Creation and Retrieval

#### Description

Write tests for creating tasks and retrieving them from the API.

#### Requirements

Completed test suite should:

- Test that `POST /tasks` creates a task and returns its data with a `200` response.
- Test that `GET /tasks` returns the created task in a list.
- Test that `GET /tasks/{task_id}` returns the requested task.
- Check relevant response fields, including the task ID, title, and completion status.

### 🛠️ Test Updates and Error Responses

#### Description

Add tests for updating tasks and requesting task IDs that do not exist.

#### Requirements

Completed test suite should:

- Test that `PUT /tasks/{task_id}` returns the updated task data.
- Test that retrieving an unknown task ID returns a `404` response.
- Test that updating an unknown task ID returns a `404` response.
- Run all tests with `pytest -q` and confirm they pass.

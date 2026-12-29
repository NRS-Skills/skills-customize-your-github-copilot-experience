# 📘 Assignment: Building REST APIs with FastAPI

## 🎯 Objective

Build a small REST API with FastAPI that creates, lists, and retrieves programming tasks.

## 📝 Tasks

### 🛠️ Set Up the FastAPI Application

#### Description

Create a FastAPI application and model the task data exchanged with API clients.

#### Requirements

Completed program should:

- Import and create a `FastAPI` application.
- Define a Pydantic model for a task.
- Define a task model that includes an integer `id`, string `title`, and boolean `completed` field.
- Start with an empty or sample task collection.

### 🛠️ Create and List Tasks

#### Description

Add endpoints that allow clients to create a task and retrieve all tasks.

#### Requirements

Completed program should:

- Implement `POST /tasks` to add a task.
- Generate a unique integer ID for each new task.
- Implement `GET /tasks` to return all tasks.
- Return an appropriate list of tasks for both operations.

### 🛠️ Retrieve and Update Tasks

#### Description

Add endpoints for accessing and updating individual tasks.

#### Requirements

Completed program should:

- Implement `GET /tasks/{task_id}` to retrieve one task.
- Return a 404 response when the task ID does not exist.
- Implement `PUT /tasks/{task_id}` to replace or update a task.
- Return updated task data and reject unknown task IDs with a 404 response.

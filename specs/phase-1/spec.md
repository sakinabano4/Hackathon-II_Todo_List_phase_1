# Feature Specification: Phase I - In-Memory Python Console App

## Overview
A command-line interface (CLI) application for managing tasks. This is the foundation of the Todo App evolution.

## User Stories
- As a user, I want to add a task so I can remember what to do.
- As a user, I want to see a list of all tasks so I can plan my day.
- As a user, I want to mark a task as complete so I can track my progress.
- As a user, I want to update a task's title or description if I made a mistake.
- As a user, I want to delete a task if it's no longer relevant.

## Functional Requirements
1.  **Add Task**: Create a new task with a title and optional description.
2.  **View Tasks**: List all tasks with their IDs, titles, status (Complete/Pending), and descriptions.
3.  **Update Task**: Edit the title and description of an existing task by its ID.
4.  **Delete Task**: Remove a task from the list by its ID.
5.  **Mark as Complete**: Toggle the completion status of a task by its ID.

## Non-Functional Requirements
- **Persistence**: Data is kept in memory (lost on program exit).
- **Interface**: Text-based console UI.
- **Language**: Python 3.13+.
- **Packaging**: Managed via `uv`.

## Acceptance Criteria
- [ ] User can input commands to perform all 5 CRUD operations.
- [ ] Tasks have a unique ID.
- [ ] The app handles invalid IDs gracefully (e.g., "Task not found").
- [ ] The app provides clear feedback for every action (e.g., "Task added successfully").

# Actionable Tasks: Phase I - In-Memory Python Console App

## T-01: Project Setup
- [ ] Initialize UV project: `uv init`
- [ ] Set Python version to 3.13: `uv python pin 3.13`
- [ ] Create directory structure: `mkdir src`

## T-02: Core Data Model
- [ ] Implement `Task` data class in `src/models.py`.
- [ ] Include fields: `id`, `title`, `description`, `is_completed`.

## T-03: Todo Service
- [ ] Implement `TodoService` in `src/service.py`.
- [ ] Add `add_task` method.
- [ ] Add `list_tasks` method.
- [ ] Add `update_task` method.
- [ ] Add `delete_task` method.
- [ ] Add `toggle_task_completeness` method.

## T-04: CLI Interface
- [ ] Implement the main loop in `src/main.py`.
- [ ] Use `argparse` or simple `input()` loop for commands.
- [ ] Integrate with `TodoService`.

## T-05: Manual Testing & Verification
- [ ] Verify Add: Add 2 tasks.
- [ ] Verify List: See both tasks.
- [ ] Verify Update: Change title of task 1.
- [ ] Verify Complete: Toggle task 2 as done.
- [ ] Verify Delete: Remove task 1.
- [ ] Final check of all requirements.

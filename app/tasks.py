"""In-memory task store and REST endpoints."""

from itertools import count

from flask import Blueprint, abort, jsonify, request

bp = Blueprint("tasks", __name__, url_prefix="/tasks")

_tasks: dict[int, dict] = {}
_ids = count(1)


@bp.get("")
def list_tasks():
    done = request.args.get("done")

    tasks = list(_tasks.values())

    if done is not None:
        if done.lower() not in ("true", "false"):
            abort(400, description="done must be true or false")

        expected = done.lower() == "true"
        tasks = [task for task in tasks if task["done"] == expected]

    return jsonify(tasks)


@bp.post("")
def create_task():
    payload = request.get_json(silent=True) or {}
    title = str(payload.get("title", "")).strip()

    if not title:
        abort(400, description="title is required")

    task = {
        "id": next(_ids),
        "title": title,
        "done": False,
    }

    _tasks[task["id"]] = task
    return jsonify(task), 201


@bp.patch("/<int:task_id>/complete")
def complete_task(task_id: int):
    task = _tasks.get(task_id) or abort(404)
    task["done"] = True
    return jsonify(task)


@bp.delete("/<int:task_id>")
def delete_task(task_id: int):
    if _tasks.pop(task_id, None) is None:
        abort(404, description=f"task {task_id} not found")
    return "", 204


def reset_store():
    """Reset the in-memory task store for tests."""
    global _ids
    _tasks.clear()
    _ids = count(1)


@bp.get("/<int:task_id>")
def get_task(task_id: int):
    task = _tasks.get(task_id) or abort(404)
    return jsonify(task)

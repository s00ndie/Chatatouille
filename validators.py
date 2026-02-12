from models import TaskStatus


ALLOWED_TRANSITIONS = {
    TaskStatus.NIEUW: [TaskStatus.IN_BEHANDELING, TaskStatus.VOLTOOID],
    TaskStatus.IN_BEHANDELING: [TaskStatus.VOLTOOID],
    TaskStatus.VOLTOOID: [],
}


def can_change_to(current: TaskStatus, new: TaskStatus) -> bool:
    return new in ALLOWED_TRANSITIONS.get(current, [])


def is_project_name_unique(projects: dict, name: str) -> bool:
    return name.lower() not in [p.lower() for p in projects.keys()]


def has_no_open_tasks(project) -> bool:
    return all(task.status == TaskStatus.VOLTOOID for task in project.tasks)


def has_task_with_title(project, title: str) -> bool:
    return any(t.title == title for t in project.tasks)
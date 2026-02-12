from datetime import datetime
from models import Task, Project, TaskStatus
from validators import can_change_to, has_task_with_title


class TaskManager:
    def __init__(self, project_manager):
        self.pm = project_manager

    def add_task(self, project_name: str, title: str, description: str = ""):
        project = self.pm.get_project(project_name)
        if not project:
            raise ValueError("Project niet gevonden")
        if project.is_closed:
            raise ValueError("Kan geen taak toevoegen aan gesloten project")
        if has_task_with_title(project, title):
            raise ValueError("Taak met deze titel bestaat al in dit project")

        task = Task(title=title, description=description)
        project.tasks.append(task)

    def update_task_status(self, project_name: str, task_title: str, new_status: TaskStatus):
        project = self.pm.get_project(project_name)
        if not project:
            raise ValueError("Project niet gevonden")

        for task in project.tasks:
            if task.title == task_title:
                if not can_change_to(task.status, new_status):
                    raise ValueError(f"Ongeldige statusovergang: van {task.status.value} naar {new_status.value}")
                task.status = new_status
                task.updated_at = datetime.now()
                return
        raise ValueError("Taak niet gevonden in dit project")

    def delete_task(self, project_name: str, task_title: str):
        project = self.pm.get_project(project_name)
        if not project:
            raise ValueError("Project niet gevonden")

        for i, task in enumerate(project.tasks):
            if task.title == task_title:
                if task.status != TaskStatus.VOLTOOID:
                    raise ValueError("Alleen voltooide taken kunnen verwijderd worden")
                del project.tasks[i]
                return
        raise ValueError("Taak niet gevonden")
from models import Project
from models import TaskStatus
from validators import is_project_name_unique, has_no_open_tasks


class ProjectManager:
    def __init__(self):
        self.projects: dict[str, Project] = {}

    def create_project(self, name: str, description: str = "") -> Project:
        if not is_project_name_unique(self.projects, name):
            raise ValueError("Projectnaam moet uniek zijn (hoofdletterongevoelig)")
        project = Project(name=name, description=description)
        self.projects[name] = project
        return project

    def get_project(self, name: str) -> Project | None:
        return self.projects.get(name)

    def list_projects(self) -> list[Project]:
        return list(self.projects.values())

    def close_project(self, name: str):
        project = self.get_project(name)
        if not project:
            raise ValueError("Project niet gevonden")
        if project.is_closed:
            raise ValueError("Project is al gesloten")
        if not has_no_open_tasks(project):
            raise ValueError("Kan project niet sluiten: er zijn nog open taken")
        project.is_closed = True

    def delete_project(self, name: str):
        project = self.get_project(name)
        if not project:
            raise ValueError("Project niet gevonden")
        if not has_no_open_tasks(project):
            raise ValueError("Kan project niet verwijderen: er zijn nog open taken")
        del self.projects[name]

    def get_projects_summary(self):
        summary = []
        for project in self.projects.values():
            counts = {
                TaskStatus.NIEUW.value: 0,
                TaskStatus.IN_BEHANDELING.value: 0,
                TaskStatus.VOLTOOID.value: 0,
            }
            for task in project.tasks:
                counts[task.status.value] += 1

            total = len(project.tasks)
            completed = counts[TaskStatus.VOLTOOID.value]
            progress = (completed / total * 100) if total > 0 else 0

            summary.append({
                "name": project.name,
                "description": project.description or "—",
                "total_tasks": total,
                "nieuw": counts[TaskStatus.NIEUW.value],
                "in_behandeling": counts[TaskStatus.IN_BEHANDELING.value],
                "voltooid": completed,
                "progress": round(progress, 1),
                "created": project.created_at.strftime("%Y-%m-%d %H:%M"),
                "status": "Gesloten" if project.is_closed else "Actief"
            })
        return summary
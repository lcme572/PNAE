import json

from domain.project import Project


class ProjectService:

    # =========================
    # СОХРАНЕНИЕ
    # =========================
    @staticmethod
    def save(project: Project, filename: str):

        data = {
            "name": project.name,
            "author": project.author,
            "organization": project.organization,
            "description": project.description,
            "calculations": project.calculations,
            "metadata": project.metadata
        }

        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)

    # =========================
    # ЗАГРУЗКА
    # =========================
    @staticmethod
    def load(filename: str) -> Project:

        with open(filename, "r", encoding="utf-8") as f:
            data = json.load(f)

        project = Project()

        project.name = data.get("name", "Новый проект")
        project.author = data.get("author", "")
        project.organization = data.get("organization", "")
        project.description = data.get("description", "")

        project.calculations = data.get("calculations", {})
        project.metadata = data.get("metadata", {})

        return project
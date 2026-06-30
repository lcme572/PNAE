from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATABASE_DIR = PROJECT_ROOT / "database"
PROJECTS_DIR = PROJECT_ROOT / "projects"
REPORTS_DIR = PROJECT_ROOT / "reports"
STANDARDS_DIR = PROJECT_ROOT / "standards"

PROJECTS_DIR.mkdir(exist_ok=True)
DATABASE_DIR.mkdir(exist_ok=True)
REPORTS_DIR.mkdir(exist_ok=True)
STANDARDS_DIR.mkdir(exist_ok=True)
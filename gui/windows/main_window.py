"""
=====================================================================
MAIN WINDOW - PNAE CALCULATOR (ИНЖЕНЕРНАЯ СИСТЕМА РАСЧЁТОВ)
=====================================================================

Главное окно приложения для расчёта оборудования атомных станций
в соответствии с нормами ПНАЭ.

---------------------------------------------------------------------
АРХИТЕКТУРА СИСТЕМЫ:
---------------------------------------------------------------------

GUI (PySide6)
    ↓
MainWindow (координация интерфейса)
    ↓
Domain Model (Project)
    ↓
Services (ProjectService)
    ↓
Файловое представление (.pnae JSON)

---------------------------------------------------------------------
ОТВЕТСТВЕННОСТЬ КЛАССА:
---------------------------------------------------------------------

MainWindow:
- управление жизненным циклом проекта
- переключение страниц интерфейса
- работа с файлами проекта (.pnae)
- отображение состояния (изменён / сохранён)
- координация всех UI модулей

---------------------------------------------------------------------
"""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QMainWindow,
    QDockWidget,
    QStackedWidget,
    QStatusBar,
    QFileDialog
)

# ----------------------------
# ДОМЕННАЯ МОДЕЛЬ
# ----------------------------
from domain.project import Project

# ----------------------------
# СЕРВИС СЕРИАЛИЗАЦИИ ПРОЕКТА
# ----------------------------
from services.project_service import ProjectService

# ----------------------------
# UI ВИДЖЕТЫ (DOCK ПАНЕЛИ)
# ----------------------------
from gui.widgets.project_tree import ProjectTree
from gui.widgets.property_panel import PropertyPanel
from gui.widgets.log_widget import LogWidget

# ----------------------------
# СТРАНИЦЫ РАСЧЁТНОЙ СИСТЕМЫ
# ----------------------------
from gui.pages.project_page import ProjectPage
from gui.pages.welcome_page import WelcomePage
from gui.pages.materials.materials_page import MaterialsPage
from gui.pages.hydrotest_page import HydroTestPage

# ----------------------------
# Редактор материалов
# ----------------------------
from gui.pages.materials.materials_page import MaterialsPage
from gui.pages.materials.material_editor import MaterialEditor

class MainWindow(QMainWindow):
    """
    Главное окно приложения PNAE Calculator.

    Реализует:
    - управление интерфейсом
    - работу с проектом
    - навигацию по расчётным разделам
    """

    def __init__(self):
        """
        Конструктор главного окна.

        Инициализирует:
        - модель проекта
        - UI компоненты
        - состояние проекта
        """

        super().__init__()

        # =========================================================
        # МОДЕЛЬ ПРОЕКТА (ЕДИНИЦА РАСЧЁТА)
        # =========================================================
        self.project = Project()

        # путь к текущему файлу проекта (.pnae)
        self.current_file = None

        # флаг изменения проекта (True = есть несохранённые изменения)
        self.is_modified = False

        # =========================================================
        # НАСТРОЙКА ГЛАВНОГО ОКНА
        # =========================================================
        self.setWindowTitle(
            f"PNAE Calculator - {self.project.name}"
        )

        self.resize(1600, 900)

        # =========================================================
        # СОЗДАНИЕ ИНТЕРФЕЙСА
        # =========================================================
        self.create_menu()   # верхнее меню (Файл / Расчёт / Отчёт)
        self.create_docks()  # боковые панели (дерево / свойства / лог)
        self.create_pages()  # центральные страницы расчёта

        # =========================================================
        # СТАТУС БАР (информационная панель)
        # =========================================================
        self.setStatusBar(QStatusBar())
        self.statusBar().showMessage("Готово")

        # установка корректного заголовка окна
        self.update_title()

    # =============================================================
    # МЕНЮ ПРИЛОЖЕНИЯ
    # =============================================================
    def create_menu(self):
        """
        Создаёт верхнее меню приложения.

        Раздел "Файл":
        - создание проекта
        - открытие проекта
        - сохранение проекта
        - выход
        """

        menu = self.menuBar()
        file_menu = menu.addMenu("Файл")

        # -------------------------
        # ДЕЙСТВИЯ (ACTIONS)
        # -------------------------
        self.new_action = file_menu.addAction("Новый проект")
        self.open_action = file_menu.addAction("Открыть проект")
        self.save_action = file_menu.addAction("Сохранить")
        self.save_as_action = file_menu.addAction("Сохранить как...")

        file_menu.addSeparator()

        self.exit_action = file_menu.addAction("Выход")

        # -------------------------
        # ПОДКЛЮЧЕНИЕ СОБЫТИЙ
        # -------------------------
        self.new_action.triggered.connect(self.new_project)
        self.open_action.triggered.connect(self.open_project)
        self.save_action.triggered.connect(self.save_project)
        self.save_as_action.triggered.connect(self.save_project_as)
        self.exit_action.triggered.connect(self.close)

        # ==================================================
        # МЕНЮ МАТЕРИАЛОВ
        # ==================================================
        materials_menu = menu.addMenu("Материалы")

        self.open_materials_action = materials_menu.addAction(
            "Библиотека материалов"
        )

        self.open_materials_action.triggered.connect(
            self.open_materials_page
        )

    # =============================================================
    # ДОК-ПАНЕЛИ (БОКОВЫЕ ПАНЕЛИ)
    # =============================================================
    def create_docks(self):
        """
        Создаёт боковые панели интерфейса:

        LEFT:
        - дерево проекта

        RIGHT:
        - свойства объекта

        BOTTOM:
        - журнал событий
        """

        # -------------------------
        # ДЕРЕВО ПРОЕКТА (НАВИГАЦИЯ)
        # -------------------------
        self.tree = ProjectTree()
        self.tree.update_project_materials(
            self.project
        )
        project_dock = QDockWidget("Проект")
        project_dock.setWidget(self.tree)

        self.addDockWidget(Qt.LeftDockWidgetArea, project_dock)

        # -------------------------
        # ПАНЕЛЬ СВОЙСТВ
        # -------------------------
        self.properties = PropertyPanel()

        properties_dock = QDockWidget("Свойства")
        properties_dock.setWidget(self.properties)

        self.addDockWidget(Qt.RightDockWidgetArea, properties_dock)

        # -------------------------
        # ЖУРНАЛ СОБЫТИЙ
        # -------------------------
        self.log_widget = LogWidget()

        log_dock = QDockWidget("Журнал")
        log_dock.setWidget(self.log_widget)

        self.addDockWidget(Qt.BottomDockWidgetArea, log_dock)

    # =============================================================
    # ЦЕНТРАЛЬНЫЕ СТРАНИЦЫ
    # =============================================================
    def create_pages(self):
        """
        Создаёт центральную область приложения (QStackedWidget)
        """

        self.pages = QStackedWidget()
        self.setCentralWidget(self.pages)

        # =====================================================
        # СОЗДАЁМ СТРАНИЦЫ (ТОЛЬКО ОДИН РАЗ)
        # =====================================================
        self.project_page = ProjectPage(self.project)
        self.welcome_page = WelcomePage()
        self.materials_page = MaterialsPage()
        self.hydrotest_page = HydroTestPage()

        # =====================================================
        # ДОБАВЛЯЕМ В STACK (ТОЛЬКО ОДИН РАЗ)
        # =====================================================
        self.pages.addWidget(self.project_page)
        self.pages.addWidget(self.welcome_page)
        self.pages.addWidget(self.materials_page)
        self.pages.addWidget(self.hydrotest_page)

        # =====================================================
        # СВЯЗЬ НАВИГАЦИИ
        # =====================================================
        self.tree.currentItemChanged.connect(self.change_page)

        # стартовая страница
        self.pages.setCurrentWidget(self.welcome_page)

        # =====================================================
        # СВЯЗЬ ИЗМЕНЕНИЙ
        # =====================================================
        self.project_page.on_change = self.mark_modified

    # =============================================================
    # НАВИГАЦИЯ ПО СТРАНИЦАМ
    # =============================================================
    def change_page(self, current, previous):
        """
        Переключает центральную страницу
        в зависимости от выбранного узла дерева проекта.
        """

        if current is None:
            return

        text = current.text(0)

        if text == "Свойства проекта":
            self.pages.setCurrentWidget(self.project_page)

        elif text == "Материалы":
            self.pages.setCurrentWidget(self.materials_page)

        elif text == "Гидроиспытания":
            self.pages.setCurrentWidget(self.hydrotest_page)

        else:
            self.pages.setCurrentWidget(self.welcome_page)

    # =============================================================
    # ЗАГОЛОВОК ОКНА
    # =============================================================
    def update_title(self):
        """
        Обновляет заголовок окна.

        Добавляет "*" если есть несохранённые изменения.
        """

        title = f"PNAE Calculator - {self.project.name}"

        if self.is_modified:
            title += " *"

        self.setWindowTitle(title)

    # =============================================================
    # СОСТОЯНИЕ ПРОЕКТА
    # =============================================================
    def mark_modified(self):
        """
        Отмечает проект как изменённый.

        Вызывается при любом изменении данных в интерфейсе.
        """

        self.is_modified = True
        self.update_title()

    # =============================================================
    # ОПЕРАЦИИ С ПРОЕКТОМ
    # =============================================================

    def new_project(self):
        """
        Создание нового проекта.
        """

        self.project = Project()
        self.current_file = None
        self.is_modified = False

        self.project_page.project = self.project

        self.project_page.name_edit.setText(self.project.name)
        self.project_page.author_edit.setText(self.project.author)
        self.project_page.organization_edit.setText(self.project.organization)
        self.project_page.description_edit.setPlainText(self.project.description)

        self.project_page.project = self.project
        self.project_page.load_from_project()

        self.update_title()
        self.log_widget.log("Создан новый проект")

    def save_project_as(self):
        """
        Сохранение проекта в новый файл (.pnae).
        """

        filename, _ = QFileDialog.getSaveFileName(
            self,
            "Сохранить проект",
            "",
            "PNAE Project (*.pnae)"
        )

        if not filename:
            return

        ProjectService.save(self.project, filename)

        self.current_file = filename
        self.is_modified = False

        self.update_title()
        self.log_widget.log(f"Сохранено: {filename}")

    def save_project(self):
        """
        Сохранение проекта в текущий файл.
        """

        if self.current_file is None:
            self.save_project_as()
            return

        ProjectService.save(self.project, self.current_file)

        self.is_modified = False
        self.update_title()

        self.log_widget.log("Проект сохранён")

    def open_project(self):
        """
        Открытие проекта из файла (.pnae).
        """

        filename, _ = QFileDialog.getOpenFileName(
            self,
            "Открыть проект",
            "",
            "PNAE Project (*.pnae)"
        )

        if not filename:
            return

        self.project = ProjectService.load(filename)

        self.project_page.project = self.project
        self.project_page.load_from_project()

        self.current_file = filename
        self.is_modified = False

        self.project_page.project = self.project

        self.project_page.name_edit.setText(self.project.name)
        self.project_page.author_edit.setText(self.project.author)
        self.project_page.organization_edit.setText(self.project.organization)
        self.project_page.description_edit.setPlainText(self.project.description)

        self.update_title()
        self.log_widget.log(f"Открыт проект: {filename}")

    def open_materials_page(self):
        """
        Переключает центральную область на страницу материалов.
        """
        self.pages.setCurrentWidget(self.materials_page)
        self.statusBar().showMessage("Справочник материалов")
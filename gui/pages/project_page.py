"""
=====================================================================
PROJECT PAGE (ИНЖЕНЕРНАЯ СТРАНИЦА ПРОЕКТА PNAE)
=====================================================================

Назначение:
-----------
UI-страница редактирования параметров проекта.

Содержит:
- общие данные проекта
- инженерные параметры (давление, температура)

Роль:
-----
View + частично Controller:
- отображает Project
- обновляет Project
- уведомляет MainWindow об изменениях
=====================================================================
"""

from PySide6.QtWidgets import (
    QWidget,
    QFormLayout,
    QLineEdit,
    QTextEdit,
    QDoubleSpinBox
)

from PySide6.QtCore import Signal


class ProjectPage(QWidget):
    """
    Страница редактирования инженерного проекта.

    Обеспечивает:
    - ввод исходных данных
    - синхронизацию с объектом Project
    - уведомление системы об изменениях
    """

    # сигнал для внешней системы (MainWindow)
    project_changed = Signal()

    def __init__(self, project):
        super().__init__()

        # =====================================================
        # ССЫЛКА НА ДОМЕННУЮ МОДЕЛЬ
        # =====================================================
        self.project = project

        # callback (используется MainWindow)
        self.on_change = None

        # =====================================================
        # LAYOUT (единая форма ввода)
        # =====================================================
        self.form = QFormLayout()
        self.setLayout(self.form)

        # =====================================================
        # ОБЩИЕ ДАННЫЕ ПРОЕКТА
        # =====================================================
        self.name_edit = QLineEdit()
        self.author_edit = QLineEdit()
        self.organization_edit = QLineEdit()
        self.description_edit = QTextEdit()

        # начальная загрузка значений
        self.name_edit.setText(project.name)
        self.author_edit.setText(project.author)
        self.organization_edit.setText(project.organization)
        self.description_edit.setPlainText(project.description)

        # =====================================================
        # ИНЖЕНЕРНЫЕ ПАРАМЕТРЫ ПНАЭ
        # =====================================================
        self.operating_pressure = QDoubleSpinBox()
        self.operating_pressure.setRange(0, 10000)
        self.operating_pressure.setSuffix(" МПа")

        self.operating_temperature = QDoubleSpinBox()
        self.operating_temperature.setRange(-200, 2000)
        self.operating_temperature.setSuffix(" °C")

        self.hydrotest_temperature = QDoubleSpinBox()
        self.hydrotest_temperature.setRange(-200, 2000)
        self.hydrotest_temperature.setSuffix(" °C")


        # =====================================================
        # РАЗМЕЩЕНИЕ ЭЛЕМЕНТОВ В ФОРМЕ
        # =====================================================
        self.form.addRow("Название проекта:", self.name_edit)
        self.form.addRow("Автор:", self.author_edit)
        self.form.addRow("Организация:", self.organization_edit)
        self.form.addRow("Описание:", self.description_edit)

        self.form.addRow("Рабочее давление:", self.operating_pressure)
        self.form.addRow("Рабочая температура:", self.operating_temperature)
        self.form.addRow("Температура гидроиспытаний:", self.hydrotest_temperature)

        # =====================================================
        # СИГНАЛЫ ИЗМЕНЕНИЙ
        # =====================================================
        self._connect_signals()

        # загрузка данных из модели (на случай открытия проекта)
        self.load_from_project()

    # =========================================================
    # ПОДКЛЮЧЕНИЕ СИГНАЛОВ
    # =========================================================
    def _connect_signals(self):
        """
        Подключает все UI-элементы к обновлению модели Project.
        """

        # текстовые поля
        self.name_edit.textChanged.connect(self.update_project)
        self.author_edit.textChanged.connect(self.update_project)
        self.organization_edit.textChanged.connect(self.update_project)
        self.description_edit.textChanged.connect(self.update_project)

        # числовые поля (инженерные параметры)
        self.operating_pressure.valueChanged.connect(self.save_to_project)
        self.operating_temperature.valueChanged.connect(self.save_to_project)
        self.hydrotest_temperature.valueChanged.connect(self.save_to_project)

    # =========================================================
    # ОБНОВЛЕНИЕ ТЕКСТОВЫХ ДАННЫХ ПРОЕКТА
    # =========================================================
    def update_project(self):
        """
        Обновляет строковые поля модели Project.
        Вызывается при изменении QText / QLineEdit.
        """

        self.project.name = self.name_edit.text()
        self.project.author = self.author_edit.text()
        self.project.organization = self.organization_edit.text()
        self.project.description = self.description_edit.toPlainText()

        self._notify_change()

    # =========================================================
    # ОБНОВЛЕНИЕ ЧИСЛОВЫХ ПАРАМЕТРОВ ПРОЕКТА
    # =========================================================
    def save_to_project(self):
        """
        Обновляет инженерные параметры модели Project.
        """

        p = self.project

        p.operating_pressure = self.operating_pressure.value()
        p.operating_temperature = self.operating_temperature.value()
        p.hydrotest_temperature = self.hydrotest_temperature.value()

        self._notify_change()

    # =========================================================
    # ЗАГРУЗКА ДАННЫХ ИЗ МОДЕЛИ В UI
    # =========================================================
    def load_from_project(self):
        """
        Заполняет интерфейс значениями из Project.

        Используется при:
        - открытии проекта
        - создании нового проекта
        """

        p = self.project

        # инженерные параметры
        self.operating_pressure.setValue(p.operating_pressure)
        self.operating_temperature.setValue(p.operating_temperature)
        self.hydrotest_temperature.setValue(p.hydrotest_temperature)

        # текстовые поля
        self.name_edit.setText(p.name)
        self.author_edit.setText(p.author)
        self.organization_edit.setText(p.organization)
        self.description_edit.setPlainText(p.description)

    # =========================================================
    # ЕДИНАЯ ТОЧКА УВЕДОМЛЕНИЯ ОБ ИЗМЕНЕНИЯХ
    # =========================================================
    def _notify_change(self):
        """
        Централизованный механизм уведомления системы об изменении.

        Используется вместо:
        - on_change callback
        - project_changed signal (в дублирующем режиме)

        Позволяет MainWindow:
        - ставить "*"
        - отслеживать состояние проекта
        """

        if self.on_change:
            self.on_change()

        self.project_changed.emit()
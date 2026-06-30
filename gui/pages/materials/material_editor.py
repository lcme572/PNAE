"""
=====================================================================
MATERIAL EDITOR
=====================================================================

Редактор материалов для базы данных ПНАЭ.

Функции:
---------
- создание материала
- редактирование материала
- ввод температурных зависимостей
- контроль корректности данных

Особенности:
-------------
✔ только числовой ввод
✔ сортировка по температуре
✔ контроль дубликатов температур
✔ отдельное диалоговое окно
=====================================================================
"""

from PySide6.QtWidgets import (
    QDialog,
    QVBoxLayout,
    QFormLayout,
    QLineEdit,
    QTextEdit,
    QPushButton,
    QTableWidget,
    QHBoxLayout,
    QDoubleSpinBox,
    QMessageBox
)

from PySide6.QtCore import Signal


class MaterialEditor(QDialog):
    """
    Диалог создания/редактирования материала.
    """

    saved = Signal(dict)

    # =========================================================
    # СОЗДАНИЕ ОКНА
    # =========================================================

    def __init__(self, material=None, parent=None):

        super().__init__(parent)

        self.setWindowTitle(
            "Редактор материала"
        )

        self.resize(1200, 700)

        # -----------------------------------------------------
        # Материал
        # -----------------------------------------------------

        self.material = material

        if self.material is None:

            self.material = {
                "id": None,
                "name": "",
                "standard": "",
                "notes": "",
                "properties": []
            }

        # -----------------------------------------------------
        # Главный Layout
        # -----------------------------------------------------

        self.main_layout = QVBoxLayout()

        self.setLayout(
            self.main_layout
        )

        # =====================================================
        # ОБЩИЕ СВЕДЕНИЯ
        # =====================================================

        form = QFormLayout()

        self.name_edit = QLineEdit(
            self.material["name"]
        )

        self.standard_edit = QLineEdit(
            self.material["standard"]
        )

        self.notes_edit = QTextEdit()

        self.notes_edit.setPlainText(
            self.material["notes"]
        )

        form.addRow(
            "Название материала:",
            self.name_edit
        )

        form.addRow(
            "Стандарт:",
            self.standard_edit
        )

        form.addRow(
            "Примечание:",
            self.notes_edit
        )

        self.main_layout.addLayout(form)

        # =====================================================
        # ТАБЛИЦА СВОЙСТВ
        # =====================================================

        self.table = QTableWidget(0, 6)

        self.table.setHorizontalHeaderLabels([
            "T, °C",
            "σт, МПа",
            "σв, МПа",
            "E, МПа",
            "ν",
            "α, 1/°C"
        ])

        self.main_layout.addWidget(
            self.table
        )

        # =====================================================
        # КНОПКИ
        # =====================================================

        button_layout = QHBoxLayout()

        self.add_btn = QPushButton(
            "Добавить точку"
        )

        self.remove_btn = QPushButton(
            "Удалить точку"
        )

        self.save_btn = QPushButton(
            "Сохранить"
        )

        self.cancel_btn = QPushButton(
            "Отмена"
        )

        button_layout.addWidget(
            self.add_btn
        )

        button_layout.addWidget(
            self.remove_btn
        )

        button_layout.addStretch()

        button_layout.addWidget(
            self.save_btn
        )

        button_layout.addWidget(
            self.cancel_btn
        )

        self.main_layout.addLayout(
            button_layout
        )

        # =====================================================
        # СИГНАЛЫ
        # =====================================================

        self.add_btn.clicked.connect(
            self.add_row
        )

        self.remove_btn.clicked.connect(
            self.remove_row
        )

        self.save_btn.clicked.connect(
            self.save
        )

        self.cancel_btn.clicked.connect(
            self.reject
        )

        # =====================================================
        # ЗАГРУЗКА ДАННЫХ
        # =====================================================

        self.load()

    # =========================================================
    # ЗАГРУЗКА МАТЕРИАЛА
    # =========================================================

    def load(self):

        self.table.setRowCount(0)

        for p in self.material["properties"]:
            self.add_row_data(p)

    # =========================================================
    # ДОБАВИТЬ ПУСТУЮ СТРОКУ
    # =========================================================

    def add_row(self):

        self.add_row_data(None)

    # =========================================================
    # УДАЛИТЬ СТРОКУ
    # =========================================================

    def remove_row(self):

        row = self.table.currentRow()

        if row < 0:
            return

        self.table.removeRow(row)

    # =========================================================
    # ДОБАВЛЕНИЕ ТЕМПЕРАТУРНОЙ ТОЧКИ
    # =========================================================

    def add_row_data(self, p):

        row = self.table.rowCount()

        self.table.insertRow(row)

        # Температура

        temperature = QDoubleSpinBox()
        temperature.setRange(-273, 2000)
        temperature.setDecimals(1)
        temperature.setValue(
            p["temperature"] if p else 20
        )

        # Предел текучести

        yield_strength = QDoubleSpinBox()
        yield_strength.setRange(0, 5000)
        yield_strength.setDecimals(1)
        yield_strength.setValue(
            p["yield_strength"] if p else 0
        )

        # Предел прочности

        ultimate_strength = QDoubleSpinBox()
        ultimate_strength.setRange(0, 5000)
        ultimate_strength.setDecimals(1)
        ultimate_strength.setValue(
            p["ultimate_strength"] if p else 0
        )

        # Модуль Юнга

        young_modulus = QDoubleSpinBox()
        young_modulus.setRange(0, 1000000)
        young_modulus.setDecimals(0)
        young_modulus.setValue(
            p["young_modulus"] if p else 0
        )

        # Коэффициент Пуассона

        poisson = QDoubleSpinBox()
        poisson.setRange(0, 0.5)
        poisson.setDecimals(4)
        poisson.setSingleStep(0.01)
        poisson.setValue(
            p["poisson_ratio"] if p else 0.30
        )

        # Коэффициент расширения

        alpha = QDoubleSpinBox()
        alpha.setRange(0, 0.0001)
        alpha.setDecimals(8)
        alpha.setSingleStep(0.000001)
        alpha.setValue(
            p["thermal_expansion"] if p else 1.2e-5
        )

        self.table.setCellWidget(row, 0, temperature)
        self.table.setCellWidget(row, 1, yield_strength)
        self.table.setCellWidget(row, 2, ultimate_strength)
        self.table.setCellWidget(row, 3, young_modulus)
        self.table.setCellWidget(row, 4, poisson)
        self.table.setCellWidget(row, 5, alpha)

    # =========================================================
    # СОХРАНЕНИЕ
    # =========================================================

    def save(self):

        # -----------------------------------------------------
        # Проверка имени
        # -----------------------------------------------------

        name = self.name_edit.text().strip()

        if not name:

            QMessageBox.warning(
                self,
                "Ошибка",
                "Введите название материала."
            )

            return

        properties = []

        temperatures = []

        # -----------------------------------------------------
        # Чтение таблицы
        # -----------------------------------------------------

        for row in range(
                self.table.rowCount()
        ):

            temperature = self.table.cellWidget(
                row, 0
            ).value()

            # проверка дубликатов температур

            if temperature in temperatures:

                QMessageBox.warning(
                    self,
                    "Ошибка",
                    f"Температура {temperature} °C "
                    f"встречается более одного раза."
                )

                return

            temperatures.append(
                temperature
            )

            properties.append({

                "temperature":
                    temperature,

                "yield_strength":
                    self.table.cellWidget(
                        row, 1
                    ).value(),

                "ultimate_strength":
                    self.table.cellWidget(
                        row, 2
                    ).value(),

                "young_modulus":
                    self.table.cellWidget(
                        row, 3
                    ).value(),

                "poisson_ratio":
                    self.table.cellWidget(
                        row, 4
                    ).value(),

                "thermal_expansion":
                    self.table.cellWidget(
                        row, 5
                    ).value()
            })

        # -----------------------------------------------------
        # СОРТИРОВКА ПО ТЕМПЕРАТУРЕ
        # -----------------------------------------------------

        properties.sort(
            key=lambda p: p["temperature"]
        )

        # -----------------------------------------------------
        # Формирование DTO
        # -----------------------------------------------------

        data = {

            "id":
                self.material["id"],

            "name":
                name,

            "standard":
                self.standard_edit.text(),

            "notes":
                self.notes_edit.toPlainText(),

            "properties":
                properties
        }

        self.saved.emit(
            data
        )

        self.accept()
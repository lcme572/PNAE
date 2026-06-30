from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QMessageBox
)

from core.materials.repository import MaterialRepository
from gui.pages.materials.material_editor import MaterialEditor


class MaterialsPage(QWidget):

    def __init__(self):
        super().__init__()

        self.repo = MaterialRepository()

        self.layout = QVBoxLayout()
        self.setLayout(self.layout)

        self.table = QTableWidget(0, 2)
        self.table.setHorizontalHeaderLabels(["ID", "Название"])
        self.table.setColumnHidden(0, True)

        self.layout.addWidget(self.table)

        btn = QHBoxLayout()

        self.add_btn = QPushButton("Создать")
        self.edit_btn = QPushButton("Редактировать")
        self.delete_btn = QPushButton("Удалить")

        btn.addWidget(self.add_btn)
        btn.addWidget(self.edit_btn)
        btn.addWidget(self.delete_btn)

        self.layout.addLayout(btn)

        self.add_btn.clicked.connect(self.create_material)
        self.edit_btn.clicked.connect(self.edit_material)
        self.delete_btn.clicked.connect(self.delete_material)

        self.load_materials()

    # =========================================================
    def load_materials(self):

        self.table.setRowCount(0)

        for m in self.repo.get_all_materials():
            row = self.table.rowCount()
            self.table.insertRow(row)

            self.table.setItem(row, 0, QTableWidgetItem(str(m.id)))
            self.table.setItem(row, 1, QTableWidgetItem(m.name))

    # =========================================================
    def _selected_id(self):

        row = self.table.currentRow()
        if row < 0:
            return None

        return int(self.table.item(row, 0).text())

    # =========================================================
    def create_material(self):
        """
        Создание нового материала.
        """

        print(">>> OPEN EDITOR")

        self.editor = MaterialEditor(parent=self)

        self.editor.saved.connect(
            self._on_saved
        )

        print(">>> BEFORE EXEC")

        result = self.editor.exec()

        print(">>> AFTER EXEC =", result)

    # =========================================================
    def edit_material(self):

        material_id = self._selected_id()

        if material_id is None:
            QMessageBox.warning(self, "Ошибка", "Выберите материал")
            return

        material = self.repo.get_material(material_id)

        # переводим в dict
        self.editor = MaterialEditor({
            "id": material.id,
            "name": material.name,
            "standard": material.standard,
            "notes": material.notes,
            "properties": [
                {
                    "temperature": p.temperature,
                    "yield_strength": p.yield_strength,
                    "ultimate_strength": p.ultimate_strength,
                    "young_modulus": p.young_modulus,
                    "poisson_ratio": p.poisson_ratio,
                    "thermal_expansion": p.thermal_expansion,
                }
                for p in material.properties
            ]
        }, parent=self)

        self.editor.saved.connect(self._on_saved)

        self.editor.show()

    # =========================================================
    def delete_material(self):

        material_id = self._selected_id()

        if material_id is None:
            QMessageBox.warning(self, "Ошибка", "Выберите материал")
            return

        self.repo.delete_material(material_id)
        self.load_materials()

    # =========================================================
    def _on_saved(self, data: dict):

        print("ON SAVED:", data["name"])
        print(">>> SAVE CLICKED")
        # обратно в domain
        from core.materials.models import Material, MaterialPropertyPoint

        material = Material(
            id=data["id"],
            name=data["name"],
            standard=data["standard"],
            notes=data["notes"],
            properties=[
                MaterialPropertyPoint(**p)
                for p in data["properties"]
            ]
        )

        if material.id is None:
            self.repo.add_material(material)
        else:
            self.repo.update_material(material)

        self.load_materials()
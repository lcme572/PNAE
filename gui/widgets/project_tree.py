"""
==========================================================
ДЕРЕВО ПРОЕКТА
==========================================================

Отображает структуру проекта.

Содержит:

- свойства проекта
- материалы проекта
- объекты
- расчёты
==========================================================
"""

from PySide6.QtWidgets import (
    QTreeWidget,
    QTreeWidgetItem
)


class ProjectTree(QTreeWidget):

    def __init__(self):

        super().__init__()

        self.setHeaderLabel("Проект")

        # ==================================================
        # СВОЙСТВА ПРОЕКТА
        # ==================================================

        self.project_info_item = QTreeWidgetItem(
            ["Свойства проекта"]
        )

        self.addTopLevelItem(
            self.project_info_item
        )

        # ==================================================
        # МАТЕРИАЛЫ ПРОЕКТА
        # ==================================================

        self.project_materials_item = QTreeWidgetItem(
            ["Материалы проекта"]
        )

        self.addTopLevelItem(
            self.project_materials_item
        )

        # ==================================================
        # ОБЪЕКТЫ ПРОЕКТА
        # ==================================================

        self.objects_item = QTreeWidgetItem(
            ["Объекты"]
        )

        self.addTopLevelItem(
            self.objects_item
        )

        # ==================================================
        # ГИДРОИСПЫТАНИЯ
        # ==================================================

        self.hydro_item = QTreeWidgetItem(
            ["Гидроиспытания"]
        )

        self.addTopLevelItem(
            self.hydro_item
        )

        # ==================================================
        # МИНИМАЛЬНЫЕ ТОЛЩИНЫ
        # ==================================================

        thickness = QTreeWidgetItem(
            ["Минимальные толщины"]
        )

        thickness.addChild(
            QTreeWidgetItem(["Обечайка"])
        )

        thickness.addChild(
            QTreeWidgetItem(["Днище"])
        )

        thickness.addChild(
            QTreeWidgetItem(["Крышка"])
        )

        self.addTopLevelItem(thickness)

        # ==================================================
        # ШПИЛЕЧНЫЕ СОЕДИНЕНИЯ
        # ==================================================

        bolts = QTreeWidgetItem(
            ["Шпилечные соединения"]
        )

        bolts.addChild(
            QTreeWidgetItem(["Усилия"])
        )

        bolts.addChild(
            QTreeWidgetItem(["Момент затяга"])
        )

        bolts.addChild(
            QTreeWidgetItem(["Статика"])
        )

        bolts.addChild(
            QTreeWidgetItem(["Циклика"])
        )

        self.addTopLevelItem(bolts)

        # ==================================================
        # ПРОЧНОСТЬ КОРПУСА
        # ==================================================

        shell = QTreeWidgetItem(
            ["Прочность корпуса"]
        )

        shell.addChild(
            QTreeWidgetItem(["Статическая"])
        )

        shell.addChild(
            QTreeWidgetItem(["Циклическая"])
        )

        self.addTopLevelItem(shell)

        self.expandAll()

    # ==================================================
    # ОБНОВЛЕНИЕ СПИСКА МАТЕРИАЛОВ
    # ==================================================

    def update_project_materials(self, project):

        self.project_materials_item.takeChildren()

        for material in project.materials:

            item = QTreeWidgetItem(
                [material.name]
            )

            self.project_materials_item.addChild(item)

        self.expandAll()
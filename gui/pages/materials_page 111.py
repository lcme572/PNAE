from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QTableWidget,
    QTableWidgetItem
)


class MaterialsPage(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()

        title = QLabel(
            "Справочник материалов"
        )

        self.table = QTableWidget()

        self.table.setColumnCount(5)

        self.table.setHorizontalHeaderLabels(
            [
                "Материал",
                "[σ]",
                "σт",
                "σв",
                "E"
            ]
        )

        self.table.setRowCount(2)

        data = [
            [
                "08Х18Н10Т",
                "137",
                "205",
                "520",
                "200000"
            ],
            [
                "10ГН2МФА",
                "180",
                "390",
                "590",
                "210000"
            ]
        ]

        for row in range(len(data)):
            for col in range(len(data[row])):

                self.table.setItem(
                    row,
                    col,
                    QTableWidgetItem(
                        data[row][col]
                    )
                )

        layout.addWidget(title)
        layout.addWidget(self.table)

        self.setLayout(layout)
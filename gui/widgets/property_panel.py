from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel
)


class PropertyPanel(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()

        layout.addWidget(
            QLabel("Свойства")
        )

        self.setLayout(layout)
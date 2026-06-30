from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QVBoxLayout
)


class WelcomePage(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()

        title = QLabel(
            "PNAE Calculator"
        )

        title.setStyleSheet(
            "font-size:24px;"
            "font-weight:bold;"
        )

        layout.addWidget(title)

        layout.addWidget(
            QLabel(
                "Система расчета прочности оборудования АЭС"
            )
        )

        layout.addStretch()

        self.setLayout(layout)
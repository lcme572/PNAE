from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QDoubleSpinBox,
    QVBoxLayout
)

from core.hydrotest.calculator import (
    HydroTestCalculator
)


class HydroTestPage(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()

        layout.addWidget(
            QLabel("Рабочее давление")
        )

        self.pressure = QDoubleSpinBox()

        self.pressure.setMaximum(1000)

        self.pressure.setValue(16)

        self.pressure.setSuffix(" МПа")

        self.result = QLabel()

        button = QPushButton(
            "Рассчитать"
        )

        button.clicked.connect(
            self.calculate
        )

        layout.addWidget(
            self.pressure
        )

        layout.addWidget(button)

        layout.addWidget(
            self.result
        )

        layout.addStretch()

        self.setLayout(layout)

    def calculate(self):

        p = self.pressure.value()

        hydro = (
            HydroTestCalculator
            .calculate(p)
        )

        self.result.setText(
            f"Рисп = {hydro:.2f} МПа"
        )
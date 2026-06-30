"""
=====================================================================
ДИАЛОГ КОНФЛИКТА МАТЕРИАЛОВ
=====================================================================

Назначение:
-----------
Показывается при попытке сохранить материал,
если материал с таким именем уже существует.

Позволяет пользователю выбрать стратегию:

1. Заменить существующий материал
2. Создать дубликат с новым именем
3. Отменить операцию

Это ключевой UX-компонент для инженерного справочника.
=====================================================================
"""

from PySide6.QtWidgets import (
    QDialog,
    QVBoxLayout,
    QLabel,
    QPushButton,
    QHBoxLayout
)


class MaterialConflictDialog(QDialog):
    """
    Диалог выбора действия при конфликте имени материала.
    """

    REPLACE = 1
    DUPLICATE = 2
    CANCEL = 3

    def __init__(self, material_name: str):
        super().__init__()

        self.setWindowTitle("Конфликт материала")

        self.result_action = self.CANCEL
        self.material_name = material_name

        # ============================
        # ОСНОВНОЙ LAYOUT
        # ============================
        layout = QVBoxLayout()
        self.setLayout(layout)

        # ============================
        # ТЕКСТ ПРЕДУПРЕЖДЕНИЯ
        # ============================
        label = QLabel(
            f"""
            Материал с именем <b>{material_name}</b> уже существует.

            Что вы хотите сделать?
            """
        )
        layout.addWidget(label)

        # ============================
        # КНОПКИ
        # ============================
        btn_layout = QHBoxLayout()

        self.replace_btn = QPushButton("Заменить")
        self.duplicate_btn = QPushButton("Дубликат")
        self.cancel_btn = QPushButton("Отмена")

        btn_layout.addWidget(self.replace_btn)
        btn_layout.addWidget(self.duplicate_btn)
        btn_layout.addWidget(self.cancel_btn)

        layout.addLayout(btn_layout)

        # ============================
        # СИГНАЛЫ
        # ============================
        self.replace_btn.clicked.connect(self._replace)
        self.duplicate_btn.clicked.connect(self._duplicate)
        self.cancel_btn.clicked.connect(self._cancel)

    # =========================================================
    # ОБРАБОТЧИКИ
    # =========================================================
    def _replace(self):
        """Пользователь выбрал замену существующего материала."""
        self.result_action = self.REPLACE
        self.accept()

    def _duplicate(self):
        """Пользователь выбрал создание дубликата."""
        self.result_action = self.DUPLICATE
        self.accept()

    def _cancel(self):
        """Пользователь отменил операцию."""
        self.result_action = self.CANCEL
        self.reject()
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QHBoxLayout, QPushButton, QWidget

class TopTabs(QWidget):
    def __init__(self, callback):
        super().__init__()
        layout = QHBoxLayout(self)
        layout.setAlignment(Qt.AlignCenter)
        self.buttons = {}
        for i, name in enumerate(["Календарь", "Специалисты", "Услуги", "Клиенты"]):
            b = QPushButton(name)
            b.setObjectName("TabButton")
            b.setProperty("active", i == 0)
            b.clicked.connect(lambda _, x=i: self.activate(x, callback))
            self.buttons[i] = b
            layout.addWidget(b)

    def activate(self, index, callback):
        for i, b in self.buttons.items():
            b.setProperty("active", i == index)
            b.style().unpolish(b)
            b.style().polish(b)
        callback(index)
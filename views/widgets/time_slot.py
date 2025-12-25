from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QFont
from PySide6.QtWidgets import QLabel, QVBoxLayout, QWidget


class TimeSlot(QWidget):
    double_clicked = Signal(str)

    def __init__(self, time):
        super().__init__()
        self.time = time
        self.setObjectName("TimeCell")

        self.setAttribute(Qt.WA_StyledBackground, True)

        v = QVBoxLayout(self)
        v.setAlignment(Qt.AlignCenter)

        lbl = QLabel(time)
        lbl.setFont(QFont("Segoe UI", 14, QFont.Bold))
        v.addWidget(lbl)

    def mouseDoubleClickEvent(self, event):
        self.double_clicked.emit(self.time)
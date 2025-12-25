from PySide6.QtCore import Qt
from PySide6.QtWidgets import QHBoxLayout, QMainWindow, QStackedWidget, QVBoxLayout, QWidget
from views.tabs.calendar_tab import CalendarView
from views.tabs.clients_tab import ClientsTab
from views.tabs.services_tab import ServicesTab
from views.tabs.specialists_tab import SpecialistsTab
from views.widgets.top_tabs import TopTabs

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.resize(1200, 800)
        self.setWindowTitle("DentaCRM")

        root = QWidget()
        layout = QVBoxLayout(root)
        self.setCentralWidget(root)

        self.stack = QStackedWidget()
        layout.addWidget(TopTabs(self.stack.setCurrentIndex))
        layout.addWidget(self.stack)

        self.stack.addWidget(CalendarView())
        self.stack.addWidget(SpecialistsTab())
        self.stack.addWidget(ServicesTab())
        self.stack.addWidget(ClientsTab())
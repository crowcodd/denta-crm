from PySide6.QtCore import QDate
from PySide6.QtWidgets import QComboBox, QDateEdit, QGridLayout, QHBoxLayout, QLabel, QPushButton, QVBoxLayout, QWidget
from controllers.appointment_controller import get_appointments_for_date, get_appointments_for_slot, get_specialists_list
from views.widgets.appointment_dialog import AppointmentDialog
from views.widgets.time_slot import TimeSlot
from views.widgets.new_appointment_dialog import NewAppointmentDialog

MOCK_TIMES = [
    "08:00", "08:30", "09:00", "09:30", "10:00", "10:30", "11:00", "11:30",
    "12:00", "12:30", "13:00", "13:30", "14:00", "15:00", "15:30", "16:30", "17:00"
]

class CalendarView(QWidget):
    def __init__(self):
        super().__init__()
        main = QVBoxLayout(self)

        filters = QHBoxLayout()
        filters.addWidget(QLabel("Специалист:"))
        self.specialist_combo = QComboBox()
        self.specialist_combo.addItems(["Все"] + get_specialists_list())
        filters.addWidget(self.specialist_combo)
        filters.addSpacing(30)
        filters.addWidget(QLabel("Дата:"))
        self.date_edit = QDateEdit()
        self.date_edit.setDate(QDate.fromString("01.01.2026", "dd.MM.yyyy"))
        self.date_edit.setCalendarPopup(True)
        filters.addWidget(self.date_edit)
        filters.addSpacing(30)
        add_button = QPushButton("+ запись")
        add_button.setObjectName("Primary")
        add_button.clicked.connect(self.add_appointment)
        filters.addWidget(add_button)
        filters.addStretch()
        main.addLayout(filters)

        self.grid = QGridLayout()
        self.grid.setSpacing(14)
        self.cells = []
        for i, t in enumerate(MOCK_TIMES):
            cell = TimeSlot(t)
            cell.double_clicked.connect(self.on_slot_double_click)
            self.cells.append(cell)
            self.grid.addWidget(cell, i // 8, i % 8)
        main.addLayout(self.grid)
        main.addStretch()

        self.date_edit.dateChanged.connect(self.refresh_calendar)
        self.specialist_combo.currentTextChanged.connect(self.refresh_calendar)
        self.refresh_calendar()

    def refresh_calendar(self):
        selected_date = self.date_edit.date().toString("dd.MM.yyyy")
        selected_specialist = self.specialist_combo.currentText()

        specialist_id = None
        if selected_specialist != "Все":
            from repositories.specialists import get_specialists
            from models.database import SessionLocal

            db = SessionLocal()
            try:
                specialists = get_specialists(db)
                specialist = next(
                    (s for s in specialists if s.fio == selected_specialist),
                    None
                )
                if specialist:
                    specialist_id = specialist.id
            finally:
                db.close()

        appointments = get_appointments_for_date(selected_date, specialist_id)

        total_specialists = 1 if specialist_id else len(get_specialists_list())

        for cell in self.cells:
            time = cell.time

            busy_specialists = {
                a["specialist"] for a in appointments if a["time"] == time
            }
            num_busy = len(busy_specialists)

            if num_busy == 0:
                cell.setProperty("busy", False)
                cell.setProperty("partial_busy", False)

            elif num_busy < total_specialists:
                cell.setProperty("busy", False)
                cell.setProperty("partial_busy", True)

            else:
                cell.setProperty("busy", True)
                cell.setProperty("partial_busy", False)

            cell.setProperty("selected", False)
            cell.style().unpolish(cell)
            cell.style().polish(cell)

    def on_slot_double_click(self, time):
        selected_date = self.date_edit.date().toString("dd.MM.yyyy")
        selected_specialist = self.specialist_combo.currentText()
        specialist_id = None
        if selected_specialist != "Все":
            from repositories.specialists import get_specialists
            from models.database import SessionLocal
            db = SessionLocal()
            try:
                specialists = get_specialists(db)
                specialist = next((s for s in specialists if s.fio == selected_specialist), None)
                if specialist:
                    specialist_id = specialist.id
            finally:
                db.close()
        appointments = get_appointments_for_slot(selected_date, time, specialist_id)
        dialog = AppointmentDialog(appointments, selected_date, time, selected_specialist)
        if dialog.exec():
            self.refresh_calendar()

    def add_appointment(self):
        selected_date = self.date_edit.date().toString("dd.MM.yyyy")
        dialog = NewAppointmentDialog(selected_date)
        if dialog.exec():
            self.refresh_calendar()
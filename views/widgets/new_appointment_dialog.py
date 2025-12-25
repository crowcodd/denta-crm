from PySide6.QtCore import QTime
from PySide6.QtWidgets import (
    QComboBox,
    QDialog,
    QFormLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
)
from controllers.appointment_controller import (
    get_clients_list,
    get_specialists_list,
    get_services_list,
    add_appointment,
)
from datetime import datetime, timedelta

class NewAppointmentDialog(QDialog):
    def __init__(self, date):
        super().__init__()
        self.date = date
        self.setWindowTitle("Новая запись")
        layout = QVBoxLayout(self)
        form = QFormLayout()

        self.client_combo = QComboBox()
        self.client_combo.addItems(get_clients_list())
        form.addRow("Клиент:", self.client_combo)

        self.specialist_combo = QComboBox()
        self.specialist_combo.addItems(get_specialists_list())
        form.addRow("Специалист:", self.specialist_combo)

        self.service_combo = QComboBox()
        services = get_services_list()
        self.service_combo.addItems([name for name, _ in services])
        self.service_durations = {name: dur for name, dur in services}
        form.addRow("Услуга:", self.service_combo)

        self.comment_edit = QLineEdit()
        self.comment_edit.setPlaceholderText("Комментарий (необязательно)")
        form.addRow("Комментарий:", self.comment_edit)

        self.start_time_edit = QLineEdit()
        self.start_time_edit.setText("09:00")
        form.addRow("Время начала:", self.start_time_edit)

        self.end_time_edit = QLineEdit()
        self.end_time_edit.setText("09:30")
        form.addRow("Время окончания:", self.end_time_edit)

        layout.addLayout(form)

        self.service_combo.currentTextChanged.connect(self.update_end_time)

        btns = QHBoxLayout()
        ok = QPushButton("Сохранить")
        ok.setObjectName("Primary")
        ok.clicked.connect(self.accept)
        cancel = QPushButton("Отмена")
        cancel.clicked.connect(self.reject)
        btns.addStretch()
        btns.addWidget(ok)
        btns.addWidget(cancel)
        layout.addLayout(btns)

    def update_end_time(self):
        service_name = self.service_combo.currentText()
        if service_name in self.service_durations:
            duration_str = self.service_durations[service_name]
            try:
                minutes = int(duration_str.split()[0])
                start_time_str = self.start_time_edit.text()
                start_time = datetime.strptime(start_time_str, "%H:%M")
                end_time = start_time + timedelta(minutes=minutes)
                self.end_time_edit.setText(end_time.strftime("%H:%M"))
            except:
                pass

    def accept(self):
        data = {
            "date": self.date,
            "time": self.start_time_edit.text(),
            "client": self.client_combo.currentText(),
            "specialist": self.specialist_combo.currentText(),
            "service": self.service_combo.currentText(),
            "comment": self.comment_edit.text().strip(),
        }
        try:
            add_appointment(data)
        except ValueError as e:
            QMessageBox.warning(self, "Нельзя создать запись", str(e))
            return
        super().accept()
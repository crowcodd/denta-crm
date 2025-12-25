from PySide6.QtWidgets import QComboBox, QDialog, QFormLayout, QHBoxLayout, QLabel, QLineEdit, QMessageBox, QPushButton, QTableWidget, QTableWidgetItem, QVBoxLayout
from controllers.appointment_controller import get_clients_list, get_specialists_list, get_services_list, add_appointment, edit_appointment, remove_appointment

class EditAppointmentDialog(QDialog):
    def __init__(self, date, time, specialist_filter, data=None):
        super().__init__()
        self.date = date
        self.setWindowTitle("Запись")
        layout = QVBoxLayout(self)
        form = QFormLayout()

        self.client_combo = QComboBox()
        self.client_combo.addItems(get_clients_list())
        form.addRow("Клиент:", self.client_combo)

        self.specialist_combo = QComboBox()
        specialists = get_specialists_list()
        if specialist_filter != "Все":
            specialists = [specialist_filter]
        self.specialist_combo.addItems(specialists)
        form.addRow("Специалист:", self.specialist_combo)

        self.service_combo = QComboBox()
        self.service_combo.addItems([name for name, _ in get_services_list()])
        form.addRow("Услуга:", self.service_combo)

        self.comment_edit = QLineEdit()
        self.comment_edit.setPlaceholderText("Комментарий (необязательно)")
        form.addRow("Комментарий:", self.comment_edit)

        self.time_edit = QLineEdit(time)
        self.time_edit.setReadOnly(True)
        form.addRow("Время:", self.time_edit)

        layout.addLayout(form)

        if data:
            self.client_combo.setCurrentText(data["client"])
            self.specialist_combo.setCurrentText(data["specialist"])
            self.service_combo.setCurrentText(data.get("service", ""))
            self.comment_edit.setText(data.get("comment", ""))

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

    def get_data(self):
        return {
            "date": self.date,
            "time": self.time_edit.text(),
            "client": self.client_combo.currentText(),
            "specialist": self.specialist_combo.currentText(),
            "service": self.service_combo.currentText(),
            "comment": self.comment_edit.text().strip(),
        }


class AppointmentDialog(QDialog):
    def __init__(self, appointments, date, time, specialist_filter):
        super().__init__()
        self.setWindowTitle(f"Записи на {date} {time}")
        self.appointments = appointments[:]
        self.date = date
        self.time = time
        self.specialist_filter = specialist_filter

        layout = QVBoxLayout(self)
        self.table = QTableWidget(0, 5)
        self.table.setHorizontalHeaderLabels(["Клиент", "Специалист", "Услуга", "Время", "Комментарий"])
        self.refresh_table()
        layout.addWidget(self.table)

        btns = QHBoxLayout()
        add = QPushButton("Добавить")
        add.setObjectName("Primary")
        add.clicked.connect(self.add_appointment)
        edit = QPushButton("Изменить")
        edit.clicked.connect(self.edit_appointment)
        delete = QPushButton("Удалить")
        delete.clicked.connect(self.delete_appointment)
        for b in (add, edit, delete):
            if b != add:
                b.setObjectName("Secondary")
            btns.addWidget(b)
        btns.addStretch()
        layout.addLayout(btns)

        close = QPushButton("Закрыть")
        close.clicked.connect(self.accept)
        layout.addWidget(close)

    def refresh_table(self):
        self.table.setRowCount(len(self.appointments))
        for r, a in enumerate(self.appointments):
            self.table.setItem(r, 0, QTableWidgetItem(a["client"]))
            self.table.setItem(r, 1, QTableWidgetItem(a["specialist"]))
            self.table.setItem(r, 2, QTableWidgetItem(a.get("service", "")))
            self.table.setItem(r, 3, QTableWidgetItem(a["time"]))
            self.table.setItem(r, 4, QTableWidgetItem(a.get("comment", "")))

    def add_appointment(self):
        dlg = EditAppointmentDialog(self.date, self.time, self.specialist_filter)
        if dlg.exec():
            data = dlg.get_data()
            try:
                appointment_data = add_appointment(data)
            except ValueError as e:
                QMessageBox.warning(self, "Нельзя создать запись", str(e))
                return
            if appointment_data:
                self.appointments.append(appointment_data)
                self.refresh_table()

    def edit_appointment(self):
        r = self.table.currentRow()
        if r < 0:
            QMessageBox.warning(self, "Ошибка", "Выберите запись для изменения")
            return
        dlg = EditAppointmentDialog(self.date, self.time, self.specialist_filter, self.appointments[r])
        if dlg.exec():
            data = dlg.get_data()
            self.appointments[r] = data
            appointment_id = self.appointments[r]["id"]

            try:
                appointment_data = edit_appointment(appointment_id, data)
            except ValueError as e:
                QMessageBox.warning(self, "Нельзя изменить запись", str(e))
                return

            if appointment_data:
                self.appointments[r] = appointment_data
                self.refresh_table()

    def delete_appointment(self):
        r = self.table.currentRow()
        if r < 0:
            QMessageBox.warning(self, "Ошибка", "Выберите запись для удаления")
            return
        if QMessageBox.question(self, "Подтверждение", "Удалить запись?") == QMessageBox.Yes:
            appointment_id = self.appointments[r]["id"]
            remove_appointment(appointment_id)
            self.appointments.pop(r)
            self.refresh_table()
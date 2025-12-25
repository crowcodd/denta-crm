from PySide6.QtCore import QDate
from PySide6.QtWidgets import (
    QDateEdit,
    QDialog,
    QFormLayout,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMessageBox,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
)

from controllers.schedules_controller import (
    get_schedule_for_specialist,
    add_schedule_for_specialist,
    edit_schedule_item,
    remove_schedule_item,
)


class ScheduleDialog(QDialog):
    def __init__(self, specialist_id: int, specialist_fio: str, parent=None):
        super().__init__(parent)
        self.specialist_id = specialist_id
        self.setWindowTitle(f"Расписание: {specialist_fio}")
        self.setMinimumWidth(600)

        layout = QVBoxLayout(self)

        header = QLabel(f"Расписание врача: {specialist_fio}")
        layout.addWidget(header)

        # Таблица расписания
        self.table = QTableWidget(0, 4)
        self.table.setHorizontalHeaderLabels(["Дата", "Начало", "Окончание", "Кабинет"])
        self.table.verticalHeader().setVisible(False)
        self.table.horizontalHeader().setStretchLastSection(True)
        layout.addWidget(self.table)

        # Форма для добавления/редактирования
        form = QFormLayout()
        self.date_edit = QDateEdit()
        self.date_edit.setCalendarPopup(True)
        self.date_edit.setDate(QDate.currentDate())
        self.start_time_edit = QLineEdit()
        self.start_time_edit.setPlaceholderText("HH:MM")
        self.end_time_edit = QLineEdit()
        self.end_time_edit.setPlaceholderText("HH:MM")
        self.room_edit = QLineEdit()

        form.addRow("Дата:", self.date_edit)
        form.addRow("Время начала:", self.start_time_edit)
        form.addRow("Время окончания:", self.end_time_edit)
        form.addRow("Кабинет:", self.room_edit)
        layout.addLayout(form)

        # Кнопки управления
        btns = QHBoxLayout()
        add_btn = QPushButton("Добавить")
        add_btn.setObjectName("Primary")
        edit_btn = QPushButton("Изменить")
        delete_btn = QPushButton("Удалить")
        close_btn = QPushButton("Закрыть")

        add_btn.clicked.connect(self._on_add)
        edit_btn.clicked.connect(self._on_edit)
        delete_btn.clicked.connect(self._on_delete)
        close_btn.clicked.connect(self.accept)

        btns.addWidget(add_btn)
        btns.addWidget(edit_btn)
        btns.addWidget(delete_btn)
        btns.addStretch()
        btns.addWidget(close_btn)
        layout.addLayout(btns)

        self._refresh()

    def _refresh(self):
        data = get_schedule_for_specialist(self.specialist_id)
        self.table.setRowCount(len(data))
        for r, item in enumerate(data):
            self.table.setItem(r, 0, QTableWidgetItem(item["date"]))
            self.table.setItem(r, 1, QTableWidgetItem(item["start_time"]))
            self.table.setItem(r, 2, QTableWidgetItem(item["end_time"]))
            self.table.setItem(r, 3, QTableWidgetItem(item["room"]))

    def _collect_form_data(self):
        date_str = self.date_edit.date().toString("dd.MM.yyyy")
        start_time = self.start_time_edit.text().strip()
        end_time = self.end_time_edit.text().strip()
        room = self.room_edit.text().strip()

        if not (start_time and end_time and room):
            QMessageBox.warning(self, "Ошибка", "Заполните все поля времени и кабинет.")
            return None

        return {
            "date": date_str,
            "start_time": start_time,
            "end_time": end_time,
            "room": room,
        }

    def _on_add(self):
        data = self._collect_form_data()
        if not data:
            return
        add_schedule_for_specialist(self.specialist_id, data)
        self._refresh()

    def _on_edit(self):
        row = self.table.currentRow()
        if row < 0:
            return
        data = self._collect_form_data()
        if not data:
            return
        edit_schedule_item(self.specialist_id, row, data)
        self._refresh()

    def _on_delete(self):
        row = self.table.currentRow()
        if row < 0:
            return
        if (
            QMessageBox.question(self, "Подтверждение", "Удалить запись расписания?")
            != QMessageBox.Yes
        ):
            return
        remove_schedule_item(self.specialist_id, row)
        self._refresh()



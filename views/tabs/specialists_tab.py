from PySide6.QtWidgets import QMessageBox

from controllers.specialists_controller import (
    get_specialists_data,
    add_specialist,
    edit_specialist,
    remove_specialist,
)
from controllers.schedules_controller import get_specialist_with_index
from views.tabs.table_view import TableView
from views.widgets.schedule_dialog import ScheduleDialog


class SpecialistsTab(TableView):
    def __init__(self):
        super().__init__(
            ["ФИО", "Телефон", "Услуги"],
            get_specialists_data,
            [
                ("fio", "ФИО", "text"),
                ("phone", "Телефон", "text"),
                ("services", "Услуги", "services_multi"),
            ],
            "Специалист",
            add_specialist,
            edit_specialist,
            remove_specialist,
            extra_buttons=[("Задать расписание", self.open_schedule)],
        )

    def open_schedule(self):
        row = self.table.currentRow()
        if row < 0:
            QMessageBox.information(self, "Расписание", "Выберите врача в таблице.")
            return

        specialist = get_specialist_with_index(row)
        if not specialist:
            QMessageBox.warning(self, "Ошибка", "Не удалось определить выбранного специалиста.")
            return

        dlg = ScheduleDialog(specialist.id, specialist.fio, self)
        dlg.exec()
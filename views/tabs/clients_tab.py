from controllers.clients_controller import get_clients_data, add_client, edit_client, remove_client
from views.tabs.table_view import TableView

class ClientsTab(TableView):
    def __init__(self):
        super().__init__(
            ["ФИО", "Телефон", "Паспорт", "СНИЛС", "Доп. инфо", "Мед. показания"],
            get_clients_data,
            [
                ("fio", "ФИО", "text"),
                ("phone", "Телефон", "text"),
                ("passport", "Паспорт", "text"),
                ("snils", "СНИЛС", "text"),
                ("info", "Доп. информация", "multiline"),
                ("medical", "Медицинские показания", "multiline"),
            ],
            "Клиент",
            add_client,
            edit_client,
            remove_client
        )
from controllers.services_controller import get_services_data, add_service, edit_service, remove_service
from views.tabs.table_view import TableView

class ServicesTab(TableView):
    def __init__(self):
        super().__init__(
            ["Название", "Цена", "Продолжительность"],
            get_services_data,
            [
                ("name", "Название", "text"),
                ("price", "Цена", "text"),
                ("duration", "Длительность", "text"),
            ],
            "Услуга",
            add_service,
            edit_service,
            remove_service
        )
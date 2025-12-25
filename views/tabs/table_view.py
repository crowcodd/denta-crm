from PySide6.QtWidgets import (
    QHBoxLayout,
    QMessageBox,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)


class TableView(QWidget):
    def __init__(
        self,
        headers,
        data_ref,
        fields,
        title,
        add_func,
        edit_func,
        delete_func,
        extra_buttons=None,
    ):
        super().__init__()
        self.data_ref = data_ref
        self.fields = fields
        self.title = title
        self.add_func = add_func
        self.edit_func = edit_func
        self.delete_func = delete_func

        layout = QVBoxLayout(self)
        btns = QHBoxLayout()

        add = QPushButton("Добавить")
        add.setObjectName("Primary")
        edit = QPushButton("Изменить")
        delete = QPushButton("Удалить")

        add.clicked.connect(self.add_item)
        edit.clicked.connect(self.edit_item)
        delete.clicked.connect(self.delete_item)

        for b in (add, edit, delete):
            btns.addWidget(b)

        # дополнительные кнопки (например, «Задать расписание»)
        if extra_buttons:
            for text, handler in extra_buttons:
                btn = QPushButton(text)
                btn.clicked.connect(handler)
                btns.addWidget(btn)

        btns.addStretch()
        layout.addLayout(btns)

        self.table = QTableWidget(0, len(headers))
        self.table.setHorizontalHeaderLabels(headers)
        self.table.verticalHeader().setVisible(False)
        self.table.horizontalHeader().setStretchLastSection(True)
        layout.addWidget(self.table)

        self.refresh()

    def refresh(self):
        data = self.data_ref()
        self.table.setRowCount(len(data))
        for r, item in enumerate(data):
            for c, key in enumerate(item.keys()):
                self.table.setItem(r, c, QTableWidgetItem(item[key]))

    def add_item(self):
        from views.widgets.edit_dialog import EditDialog
        dlg = EditDialog(f"Добавить: {self.title}", self.fields)
        if dlg.exec():
            self.add_func(dlg.get_data())
            self.refresh()

    def edit_item(self):
        r = self.table.currentRow()
        if r < 0:
            return
        data = self.data_ref()
        if r >= len(data):
            return
        from views.widgets.edit_dialog import EditDialog
        dlg = EditDialog(f"Изменить: {self.title}", self.fields, data[r])
        if dlg.exec():
            self.edit_func(r, dlg.get_data())
            self.refresh()

    def delete_item(self):
        r = self.table.currentRow()
        if r < 0:
            return
        if QMessageBox.question(self, "Подтверждение", "Удалить запись?") == QMessageBox.Yes:
            self.delete_func(r)
            self.refresh()
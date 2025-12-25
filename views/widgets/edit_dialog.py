from PySide6.QtWidgets import (
    QDialog,
    QFormLayout,
    QHBoxLayout,
    QListWidget,
    QListWidgetItem,
    QLineEdit,
    QPushButton,
    QTextEdit,
    QVBoxLayout,
)
from PySide6.QtCore import Qt

from controllers.services_controller import get_services_data

class EditDialog(QDialog):
    def __init__(self, title, fields, data=None):
        super().__init__()
        self.setWindowTitle(title)
        self.fields = fields
        self.inputs = {}

        layout = QVBoxLayout(self)
        form = QFormLayout()

        for key, label, widget_type in fields:
            if widget_type == "text":
                w = QLineEdit()
                if data:
                    w.setText(data.get(key, ""))
            elif widget_type == "multiline":
                w = QTextEdit()
                if data:
                    w.setPlainText(data.get(key, ""))
            elif widget_type == "services_multi":
                # список услуг клиники с чекбоксами
                w = QListWidget()
                w.setSelectionMode(QListWidget.NoSelection)
                services = get_services_data()
                selected_services = set()
                if data and data.get(key):
                    selected_services = {
                        part.strip()
                        for part in data.get(key, "").split(",")
                        if part.strip()
                    }
                for svc in services:
                    name = svc.get("name", "")
                    item = QListWidgetItem(name)
                    item.setFlags(item.flags() | Qt.ItemIsUserCheckable)
                    item.setCheckState(Qt.Checked if name in selected_services else Qt.Unchecked)
                    w.addItem(item)
            else:
                w = QLineEdit()
                if data:
                    w.setText(data.get(key, ""))

            self.inputs[key] = w
            form.addRow(label, w)

        layout.addLayout(form)

        btns = QHBoxLayout()
        ok = QPushButton("Сохранить")
        ok.setObjectName("Primary")
        cancel = QPushButton("Отмена")
        cancel.clicked.connect(self.reject)
        ok.clicked.connect(self.accept)
        btns.addStretch()
        btns.addWidget(ok)
        btns.addWidget(cancel)
        layout.addLayout(btns)

    def get_data(self):
        result = {}
        for k, w in self.inputs.items():
            if isinstance(w, QLineEdit):
                result[k] = w.text()
            elif isinstance(w, QTextEdit):
                result[k] = w.toPlainText()
            elif isinstance(w, QListWidget):
                selected = []
                for i in range(w.count()):
                    item = w.item(i)
                    if item.checkState():
                        selected.append(item.text())
                result[k] = ", ".join(selected)
            else:
                result[k] = ""
        return result
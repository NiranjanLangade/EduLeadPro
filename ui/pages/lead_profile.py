from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QLabel,
    QLineEdit, QTextEdit, QPushButton,
    QComboBox, QHBoxLayout
)


class LeadProfileDialog(QDialog):
    def __init__(self, lead_data, model):
        super().__init__()

        self.lead_data = lead_data
        self.model = model

        self.setWindowTitle("Lead Profile")
        self.resize(400, 500)

        layout = QVBoxLayout(self)

        self.name_input = QLineEdit(lead_data[1])
        self.phone_input = QLineEdit(lead_data[2])
        self.course_input = QLineEdit(lead_data[3])
        self.source_input = QLineEdit(lead_data[4])

        self.status_combo = QComboBox()
        self.status_combo.addItems(["New", "Contacted", "Interested", "Joined"])
        self.status_combo.setCurrentText(lead_data[5])

        self.priority_combo = QComboBox()
        self.priority_combo.addItems(["Cold", "Warm", "Hot"])
        self.priority_combo.setCurrentText(lead_data[6])

        self.notes_input = QTextEdit(lead_data[8] if lead_data[8] else "")

        layout.addWidget(QLabel("Name"))
        layout.addWidget(self.name_input)

        layout.addWidget(QLabel("Phone"))
        layout.addWidget(self.phone_input)

        layout.addWidget(QLabel("Course"))
        layout.addWidget(self.course_input)

        layout.addWidget(QLabel("Source"))
        layout.addWidget(self.source_input)

        layout.addWidget(QLabel("Status"))
        layout.addWidget(self.status_combo)

        layout.addWidget(QLabel("Priority"))
        layout.addWidget(self.priority_combo)

        layout.addWidget(QLabel("Notes"))
        layout.addWidget(self.notes_input)

        save_btn = QPushButton("Save Changes")
        save_btn.clicked.connect(self.save_changes)
        layout.addWidget(save_btn)

    def save_changes(self):
        cursor = self.model.conn.cursor()
        cursor.execute("""
            UPDATE leads
            SET name=?, phone=?, course=?, source=?,
                status=?, priority=?, notes=?
            WHERE id=?
        """, (
            self.name_input.text(),
            self.phone_input.text(),
            self.course_input.text(),
            self.source_input.text(),
            self.status_combo.currentText(),
            self.priority_combo.currentText(),
            self.notes_input.toPlainText(),
            self.lead_data[0]
        ))

        self.model.conn.commit()
        self.accept()

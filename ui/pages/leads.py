from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel,
    QPushButton, QHBoxLayout,
    QLineEdit, QTableWidget,
    QTableWidgetItem
)

from database.models import LeadModel


class LeadsPage(QWidget):
    def __init__(self):
        super().__init__()

        self.model = LeadModel()

        layout = QVBoxLayout(self)

        title = QLabel("Leads Management")
        title.setStyleSheet("font-size: 22px; font-weight: bold;")
        layout.addWidget(title)

        # Add Lead Form
        form_layout = QHBoxLayout()

        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Name")

        self.phone_input = QLineEdit()
        self.phone_input.setPlaceholderText("Phone")

        self.course_input = QLineEdit()
        self.course_input.setPlaceholderText("Course")

        self.source_input = QLineEdit()
        self.source_input.setPlaceholderText("Source")

        add_btn = QPushButton("Add Lead")
        add_btn.clicked.connect(self.add_lead)

        form_layout.addWidget(self.name_input)
        form_layout.addWidget(self.phone_input)
        form_layout.addWidget(self.course_input)
        form_layout.addWidget(self.source_input)
        form_layout.addWidget(add_btn)

        layout.addLayout(form_layout)

        # Table
        self.table = QTableWidget()
        layout.addWidget(self.table)

        self.load_data()

    def add_lead(self):
        name = self.name_input.text()
        phone = self.phone_input.text()
        course = self.course_input.text()
        source = self.source_input.text()

        if name and phone:
            self.model.add_lead(name, phone, course, source)
            self.load_data()

            self.name_input.clear()
            self.phone_input.clear()
            self.course_input.clear()
            self.source_input.clear()

    def load_data(self):
        leads = self.model.get_all_leads()

        self.table.setRowCount(len(leads))
        self.table.setColumnCount(8)
        self.table.setHorizontalHeaderLabels([
            "ID", "Name", "Phone", "Course",
            "Source", "Status", "Priority", "Counselor"
        ])

        for row_index, lead in enumerate(leads):
            for col_index in range(8):
                self.table.setItem(
                    row_index,
                    col_index,
                    QTableWidgetItem(str(lead[col_index]))
                )

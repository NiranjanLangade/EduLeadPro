from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel,
    QPushButton, QHBoxLayout,
    QLineEdit, QTableWidget,
    QTableWidgetItem, QComboBox,
    QMessageBox
)
from PySide6.QtCore import Qt
from ui.pages.lead_profile import LeadProfileDialog
from database.models import LeadModel


class LeadsPage(QWidget):
    def __init__(self):
        super().__init__()

        self.model = LeadModel()

        layout = QVBoxLayout(self)

        title = QLabel("Leads Management")
        title.setStyleSheet("font-size: 22px; font-weight: bold;")
        layout.addWidget(title)

        # Top Bar
        top_bar = QHBoxLayout()

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search by Name or Phone")
        self.search_input.textChanged.connect(self.load_data)

        top_bar.addWidget(self.search_input)

        layout.addLayout(top_bar)

        # Table
        self.table = QTableWidget()
        self.table.setColumnCount(9)
        self.table.setHorizontalHeaderLabels([
            "ID", "Name", "Phone", "Course",
            "Source", "Status", "Priority",
            "Counselor", "Actions"
        ])
        self.table.horizontalHeader().setStretchLastSection(True)
        layout.addWidget(self.table)
        self.table.cellDoubleClicked.connect(self.open_profile)


        self.load_data()

    def load_data(self):
        search_text = self.search_input.text()
        leads = self.model.get_all_leads(search_text)

        self.table.setRowCount(len(leads))

        for row_index, lead in enumerate(leads):

            # Normal Fields
            for col_index in range(5):
                self.table.setItem(
                    row_index,
                    col_index,
                    QTableWidgetItem(str(lead[col_index]))
                )

            # Status Dropdown
            status_combo = QComboBox()
            status_combo.addItems(["New", "Contacted", "Interested", "Joined"])
            status_combo.setCurrentText(lead[5])
            status_combo.currentTextChanged.connect(
                lambda value, lid=lead[0]: self.model.update_lead(lid, status=value)
            )
            self.table.setCellWidget(row_index, 5, status_combo)

            # Priority Dropdown
            priority_combo = QComboBox()
            priority_combo.addItems(["Cold", "Warm", "Hot"])
            priority_combo.setCurrentText(lead[6])
            priority_combo.currentTextChanged.connect(
                lambda value, lid=lead[0]: self.model.update_lead(lid, priority=value)
            )
            self.table.setCellWidget(row_index, 6, priority_combo)

            # Counselor
            self.table.setItem(
                row_index, 7,
                QTableWidgetItem(str(lead[7] if lead[7] else ""))
            )

            # Delete Button
            delete_btn = QPushButton("Delete")
            delete_btn.clicked.connect(
                lambda _, lid=lead[0]: self.delete_lead(lid)
            )
            self.table.setCellWidget(row_index, 8, delete_btn)

    def delete_lead(self, lead_id):
        reply = QMessageBox.question(
            self,
            "Confirm Delete",
            "Are you sure you want to delete this lead?",
            QMessageBox.Yes | QMessageBox.No
        )

        if reply == QMessageBox.Yes:
            self.model.delete_lead(lead_id)
            self.load_data()

    def open_profile(self, row, column):
        lead_id = int(self.table.item(row, 0).text())
        leads = self.model.get_all_leads()

        for lead in leads:
            if lead[0] == lead_id:
                dialog = LeadProfileDialog(lead, self.model)
            if dialog.exec():
                self.load_data()
            break


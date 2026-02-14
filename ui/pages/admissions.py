from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel

class AdmissionsPage(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)
        title = QLabel("Admissions")
        title.setStyleSheet("font-size: 22px; font-weight: bold;")
        layout.addWidget(title)

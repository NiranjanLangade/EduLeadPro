from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel

class CampaignsPage(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)
        title = QLabel("Campaigns")
        title.setStyleSheet("font-size: 22px; font-weight: bold;")
        layout.addWidget(title)

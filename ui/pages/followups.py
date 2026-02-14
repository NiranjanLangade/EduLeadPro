from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel

class FollowupsPage(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)
        title = QLabel("Followups")
        title.setStyleSheet("font-size: 22px; font-weight: bold;")
        layout.addWidget(title)

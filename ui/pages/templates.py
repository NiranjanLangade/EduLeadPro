from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel

class TemplatesPage(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)
        title = QLabel("Templates")
        title.setStyleSheet("font-size: 22px; font-weight: bold;")
        layout.addWidget(title)

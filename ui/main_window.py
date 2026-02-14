from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QStackedWidget
)
from PySide6.QtCore import Qt

from ui.pages.dashboard import DashboardPage
from ui.pages.leads import LeadsPage
from ui.pages.campaigns import CampaignsPage
from ui.pages.followups import FollowupsPage
from ui.pages.admissions import AdmissionsPage
from ui.pages.reports import ReportsPage
from ui.pages.templates import TemplatesPage
from ui.pages.settings import SettingsPage


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("EduLead Pro")
        self.resize(1200, 750)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QHBoxLayout(central_widget)

        # Sidebar
        self.sidebar = QWidget()
        self.sidebar.setObjectName("Sidebar")
        self.sidebar.setFixedWidth(220)

        sidebar_layout = QVBoxLayout(self.sidebar)
        sidebar_layout.setAlignment(Qt.AlignTop)

        self.buttons = {}

        menu_items = [
            ("📊 Dashboard", 0),
            ("👥 Leads", 1),
            ("💬 Campaigns", 2),
            ("📞 Followups", 3),
            ("💰 Admissions", 4),
            ("📈 Reports", 5),
            ("📝 Templates", 6),
            ("⚙ Settings", 7),
        ]

        for text, index in menu_items:
            btn = QPushButton(text)
            btn.setCheckable(True)
            btn.clicked.connect(lambda checked, i=index: self.switch_page(i))
            sidebar_layout.addWidget(btn)
            self.buttons[index] = btn

        main_layout.addWidget(self.sidebar)

        # Main Content Area
        self.stack = QStackedWidget()
        self.stack.addWidget(DashboardPage())
        self.stack.addWidget(LeadsPage())
        self.stack.addWidget(CampaignsPage())
        self.stack.addWidget(FollowupsPage())
        self.stack.addWidget(AdmissionsPage())
        self.stack.addWidget(ReportsPage())
        self.stack.addWidget(TemplatesPage())
        self.stack.addWidget(SettingsPage())

        main_layout.addWidget(self.stack)

        self.switch_page(0)

    def switch_page(self, index):
        self.stack.setCurrentIndex(index)
        for i, btn in self.buttons.items():
            btn.setChecked(i == index)

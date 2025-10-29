# ui/pet_info.py
from PyQt5.QtWidgets import QWidget, QLabel, QVBoxLayout
from core.pet import Pet

class PetInfoWindow(QWidget):
    """A simple popup window showing current pet information."""
    def __init__(self):
        super().__init__()
        self.pet = Pet()
        self.setWindowTitle("🐾 Current Pet")
        self.resize(250, 150)

        layout = QVBoxLayout()
        title = QLabel("Your companion:")
        title.setStyleSheet("font-weight: bold; font-size: 16px;")

        info = QLabel(self.pet.get_status())
        info.setStyleSheet("font-size: 14px; color: #444;")

        layout.addWidget(title)
        layout.addWidget(info)
        self.setLayout(layout)

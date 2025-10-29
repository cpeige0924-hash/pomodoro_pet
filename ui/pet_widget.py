# ui/pet_widget.py
from PyQt5.QtWidgets import QLabel
from PyQt5.QtCore import QTimer, Qt
from core.pet import Pet
from core.ascii_art import get_pet_ascii


class PetWidget(QLabel):
    """Display an ASCII pet that changes with growth and mood."""
    def __init__(self):
        super().__init__()
        self.pet = Pet()
        self.setAlignment(Qt.AlignCenter)
        # 等宽字体才能正确显示 ASCII 图案
        self.setStyleSheet("font-family: 'Courier New'; font-size: 13px; line-height: 90%;")
        self.update_art()

        # 每 6 秒刷新一次（可以改）
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_art)
        self.timer.start(6000)

    def update_art(self):
        s = self.pet.data["species"]
        g = self.pet.data["growth"]
        m = self.pet.data["mood"]
        art = get_pet_ascii(s, g, m)
        self.setText(art)

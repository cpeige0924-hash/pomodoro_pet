from PyQt5.QtWidgets import (
    QApplication, QWidget, QPushButton, QVBoxLayout, QLabel,
    QStackedWidget, QHBoxLayout, QMessageBox
)
import sys
from core.timer import PomodoroTimer


class MenuPage(QWidget):
    """主菜单页面"""
    def __init__(self, start_pomodoro_callback):
        super().__init__()
        self.start_pomodoro_callback = start_pomodoro_callback
        self.selected_minutes = None

        # --- UI elements ---
        self.title = QLabel("🍅 Pomodoro Pet")
        self.title.setStyleSheet("font-size: 20px; font-weight: bold;")

        self.label = QLabel("Select your session length:")
        self.label.setStyleSheet("font-size: 14px;")

        self.btn_25 = QPushButton("25 min")
        self.btn_50 = QPushButton("50 min")
        self.btn_start = QPushButton("Start")

        # --- Layout setup ---
        mode_layout = QHBoxLayout()
        mode_layout.addWidget(self.btn_25)
        mode_layout.addWidget(self.btn_50)

        layout = QVBoxLayout()
        layout.addWidget(self.title)
        layout.addWidget(self.label)
        layout.addLayout(mode_layout)
        layout.addWidget(self.btn_start)
        self.setLayout(layout)

        # --- Button connections ---
        self.btn_25.clicked.connect(lambda: self.select_mode(25))
        self.btn_50.clicked.connect(lambda: self.select_mode(50))
        self.btn_start.clicked.connect(self.start_pomodoro)

    def select_mode(self, minutes):
        """用户选择 25 或 50 分钟"""
        self.selected_minutes = minutes
        self.label.setText(f"Selected: {minutes} min mode")

    def start_pomodoro(self):
        """开始番茄钟"""
        if not self.selected_minutes:
            QMessageBox.warning(self, "No mode selected", "Please choose a session length first.")
            return
        self.start_pomodoro_callback(self.selected_minutes)


class PomodoroPage(QWidget):
    """番茄钟页面"""
    def __init__(self, duration_minutes, back_to_menu):
        super().__init__()
        self.back_to_menu = back_to_menu
        self.timer = PomodoroTimer(duration_minutes=duration_minutes)

        self.label = QLabel("Time left: 00:00")
        self.label.setStyleSheet("font-size:16px;")
        self.pause_btn = QPushButton("Pause")
        self.quit_btn = QPushButton("Quit")

        self.pause_btn.clicked.connect(self.pause_timer)
        self.quit_btn.clicked.connect(self.quit_to_menu)

        layout = QVBoxLayout()
        layout.addWidget(QLabel(f"Pomodoro Session: {duration_minutes} min"))
        layout.addWidget(self.label)
        layout.addWidget(self.pause_btn)
        layout.addWidget(self.quit_btn)
        self.setLayout(layout)

        self.timer.start(on_tick=self.update_label, on_finish=self.finish_timer)

    def update_label(self, remaining):
        minutes = int(remaining // 60)
        seconds = int(remaining % 60)
        self.label.setText(f"Time left: {minutes:02d}:{seconds:02d}")

    def pause_timer(self):
        if self.timer.running:
            self.timer.pause()
            self.pause_btn.setText("Resume")
        else:
            self.timer.start(on_tick=self.update_label, on_finish=self.finish_timer)
            self.pause_btn.setText("Pause")

    def quit_to_menu(self):
        reply = QMessageBox.question(
            self, "Quit Pomodoro", "Are you sure you want to quit this Pomodoro?",
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            self.timer.stop()
            self.back_to_menu()

    def finish_timer(self):
        QMessageBox.information(self, "Finished", "🍅 Pomodoro complete!")
        self.back_to_menu()


class MainWindow(QWidget):
    """控制页面切换"""
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Pomodoro Pet 🍅")
        self.resize(400, 300)

        self.stack = QStackedWidget()
        self.menu_page = MenuPage(self.start_pomodoro)
        self.stack.addWidget(self.menu_page)

        layout = QVBoxLayout()
        layout.addWidget(self.stack)
        self.setLayout(layout)

    def start_pomodoro(self, minutes):
        """切换到 Pomodoro 页面"""
        self.pomodoro_page = PomodoroPage(minutes, self.show_menu)
        self.stack.addWidget(self.pomodoro_page)
        self.stack.setCurrentWidget(self.pomodoro_page)

    def show_menu(self):
        """返回主菜单"""
        self.stack.setCurrentWidget(self.menu_page)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())


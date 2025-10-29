# main.py
import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QPushButton, QVBoxLayout, QLabel,
    QStackedWidget, QHBoxLayout, QMessageBox
)
from core.timer import PomodoroTimer
from core.pet import Pet
from data.storage import save_state, load_state
from ui.pet_widget import PetWidget

class MenuPage(QWidget):
    """Main menu page."""
    def __init__(self, start_pomodoro_callback, state):
        super().__init__()
        self.start_pomodoro_callback = start_pomodoro_callback
        self.state = state
        self.selected_minutes = None

        # --- Title and stats ---
        title = QLabel("🍅 Pomodoro Pet")
        title.setStyleSheet("font-size: 20px; font-weight: bold;")

        stats = QLabel(
            f"Completed: {self.state.get('completed_sessions', 0)} | "
            f"Abandoned: {self.state.get('abandoned_sessions', 0)}"
        )
        stats.setStyleSheet("font-size: 12px; color: gray;")

        # --- Pet button ---
        self.btn_pet = QPushButton("🐾 Current Pet")
        self.btn_pet.clicked.connect(self.show_pet_info)

        # --- Mode selection ---
        label = QLabel("Select your session length:")
        label.setStyleSheet("font-size: 14px;")
        self.btn_25 = QPushButton("25 min")
        self.btn_50 = QPushButton("50 min")
        self.btn_start = QPushButton("Start")

        mode_layout = QHBoxLayout()
        mode_layout.addWidget(self.btn_25)
        mode_layout.addWidget(self.btn_50)

        layout = QVBoxLayout()
        layout.addWidget(title)
        layout.addWidget(stats)
        layout.addWidget(self.btn_pet)
        layout.addWidget(label)
        layout.addLayout(mode_layout)
        layout.addWidget(self.btn_start)
        self.setLayout(layout)

        # --- Button events ---
        self.btn_25.clicked.connect(lambda: self.select_mode(25))
        self.btn_50.clicked.connect(lambda: self.select_mode(50))
        self.btn_start.clicked.connect(self.start_pomodoro)

    def select_mode(self, minutes):
        self.selected_minutes = minutes
        # reset both buttons
        self.btn_25.setStyleSheet("")
        self.btn_50.setStyleSheet("")
        # highlight the chosen one
        if minutes == 25:
            self.btn_25.setStyleSheet("background-color: lightgreen; font-weight: bold;")
        else:
            self.btn_50.setStyleSheet("background-color: lightgreen; font-weight: bold;")


    def start_pomodoro(self):
        if not self.selected_minutes:
            QMessageBox.warning(self, "No mode selected", "Please choose a session length first.")
            return
        self.start_pomodoro_callback(self.selected_minutes)

    def show_pet_info(self):
        from ui.pet_info import PetInfoWindow
        self.pet_window = PetInfoWindow()
        self.pet_window.show()


class PomodoroPage(QWidget):
    """Pomodoro countdown page."""
    def __init__(self, duration_minutes, on_finished, on_quit):
        super().__init__()
        self.on_finished = on_finished
        self.on_quit = on_quit
        self.timer = PomodoroTimer(duration_minutes=duration_minutes)
        self.pet = Pet()

        # --- UI elements ---
        pet_label = QLabel(f"🐾 {self.pet.get_status()}")
        pet_label.setStyleSheet("font-size: 13px; color: gray;")

        self.label = QLabel("Time left: 00:00")
        self.label.setStyleSheet("font-size:16px;")

        self.pause_btn = QPushButton("Pause")
        self.quit_btn = QPushButton("Quit")
        self.pause_btn.clicked.connect(self.pause_timer)
        self.quit_btn.clicked.connect(self.quit_to_menu)

        layout = QVBoxLayout()
        layout.addWidget(QLabel(f"Pomodoro Session: {duration_minutes} min"))
        self.pet_display = PetWidget()
        layout.addWidget(self.pet_display)
        layout.addWidget(pet_label)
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
            self, "Quit Pomodoro",
            "Are you sure you want to quit this Pomodoro?",
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            try:
                self.timer.quit()
            except AttributeError:
                self.timer.stop()
            self.on_quit()

    def finish_timer(self):
        QMessageBox.information(self, "Finished", "🍅 Pomodoro complete!")
        self.on_finished()


class MainWindow(QWidget):
    """Main window controlling page switching and save states."""
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Pomodoro Pet 🍅")
        self.resize(400, 300)

        self.state = load_state()
        self.pet = Pet()

        self.stack = QStackedWidget()
        self.menu_page = MenuPage(self.start_pomodoro, self.state)
        self.stack.addWidget(self.menu_page)

        layout = QVBoxLayout()
        layout.addWidget(self.stack)
        self.setLayout(layout)

    def start_pomodoro(self, minutes):
        self.state["mode"] = minutes
        self.state["remaining"] = minutes * 60
        pomodoro_page = PomodoroPage(
            duration_minutes=minutes,
            on_finished=self.on_pomodoro_finished,
            on_quit=self.on_pomodoro_quit
        )
        self.stack.addWidget(pomodoro_page)
        self.stack.setCurrentWidget(pomodoro_page)

    def on_pomodoro_finished(self):
        self.state["completed_sessions"] = self.state.get("completed_sessions", 0) + 1
        self.state["remaining"] = None
        self.pet.grow()
        save_state(self.state)
        self.show_menu()

    def on_pomodoro_quit(self):
        self.state["abandoned_sessions"] = self.state.get("abandoned_sessions", 0) + 1
        self.state["remaining"] = None
        self.pet.sad()
        save_state(self.state)
        self.show_menu()

    def show_menu(self):
        """Return to main menu and refresh statistics."""
        # Rebuild the menu page so that stats update immediately
        self.stack.removeWidget(self.menu_page)
        self.menu_page = MenuPage(self.start_pomodoro, self.state)
        self.stack.addWidget(self.menu_page)
        self.stack.setCurrentWidget(self.menu_page)

    def closeEvent(self, event):
        save_state(self.state)
        event.accept()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())

import sys
import threading
from PyQt6 import QtWidgets, QtCore
import keyboard

class AssistantWindow(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowFlags(
            QtCore.Qt.WindowType.FramelessWindowHint | QtCore.Qt.WindowType.WindowStaysOnTopHint        
        )

        self.setGeometry(500, 300, 400, 200)
        self.setStyleSheet("background-color: #222; color: white; font-size: 14px;")
        self.init_ui()

    def init_ui(self):
        # Sound bar placeholder
        layout = QtWidgets.QVBoxLayout()
        self.sound_bar = QtWidgets.QProgressBar()
        self.sound_bar.setMaximum(100)
        layout.addWidget(self.sound_bar)

        # CPU/RAM info
        self.system_label = QtWidgets.QLabel("CPU: 0% | RAM: 0%")
        layout.addWidget(self.system_label)

        self.setLayout(layout)


    def start_recording(self):
        self.is_recording = True
        self.sound_bar.setValue(0)
        self.recording_data = []


        self.timer.start(50)

        threading.Thread(target=self.record_audio, daemon=True).start()


    def record_audio(self):
        duration = 3
        pass

    def toggle_visibility(self):
        if self.isVisible():
            self.hide()
        else:
            self.show()

def run_hotkey(window):
    keyboard.add_hotkey("shift+alt+ctrl", window.toggle_visibility)
    keyboard.wait()


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = AssistantWindow()

    # Start hotkey listener in a separate thread
    hotkey_thread = threading.Thread(target=run_hotkey, args=(window,), daemon=True)
    hotkey_thread.start()

    window.show()
    sys.exit(app.exec())
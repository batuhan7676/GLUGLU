from PySide6.QtWidgets import QApplication, QLabel, QMainWindow, QVBoxLayout, QWidget, QPushButton, QGridLayout
import sys 
import random
from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QFont, QColor, QIcon


class Color:
    def __init__(self, name, qcolor):
        self.name = name
        self.qcolor = qcolor
    
    def lighter(self, factor=1.2):
        lighter_color = self.qcolor.lighter(int(factor * 200))
        return Color(self.name + " (lighter)", lighter_color)
    
class ColorRush(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Color Rush")


        
        self.setGeometry(100, 100, 600, 400)

        self.colors = [
            Color("Red", QColor(255, 0, 0)),
            Color("Green", QColor(0, 255, 0)),
            Color("Blue", QColor(0, 0, 255)),
            Color("Yellow", QColor(255, 255, 0)),
            Color("Cyan", QColor(0, 255, 255)),
            Color("Magenta", QColor(255, 0, 255)),
        ]

        self.sequence = []
        self.player_sequence = []
        self.index = 0
        self.score = 0 
        self.speed = 800  # Initial speed in milliseconds
        self.initUI()
        self.timer = QTimer()
        self.timer.timeout.connect(self.show_sequence)
        self.is_game_over = False
    
        
    def initUI(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        self.layout = QVBoxLayout()
        central_widget.setLayout(self.layout)
        
        self.score_label = QLabel("Score: 0")
        self.score_label.setFont(QFont("Arial", 16))
        self.layout.addWidget(self.score_label, alignment=Qt.AlignCenter)
        
        self.grid_layout = QGridLayout()
        self.layout.addLayout(self.grid_layout)
        
        self.buttons = []
        for i, color in enumerate(self.colors):
            button = QPushButton()
            button.setStyleSheet(f"background-color: {color.qcolor.name()};")
            button.clicked.connect(lambda checked, c=color: self.handle_player_input(c))
            self.buttons.append(button)
            self.grid_layout.addWidget(button, i // 3, i % 3)
        
        self.start_button = QPushButton("Start Game")
        self.start_button.clicked.connect(self.start_game)
        self.layout.addWidget(self.start_button, alignment=Qt.AlignCenter)
    
    def start_game(self):
        self.sequence = []
        self.player_sequence = []
        self.index = 0
        self.score = 0
        self.speed = 800
        self.score_label.setText("Score: 0")
        self.next_round()
        if self.is_game_over:
            self.game_over_restart()

    def next_round(self):
        self.player_sequence = []
        self.index = 0
        next_color = random.choice(self.colors)
        self.sequence.append(next_color)
        self.timer.start(self.speed)
    
    def show_sequence(self):
        if self.index < len(self.sequence):
            color = self.sequence[self.index]
            self.flash_button(color)
            self.index += 1
        else:
            self.timer.stop()
            self.index = 0 
    def flash_button(self, color):
        for button in self.buttons:
            if button.styleSheet() == f"background-color: {color.qcolor.name()};":
                original_color = button.palette().button().color()
                button.setStyleSheet(f"background-color: {color.lighter().qcolor.name()};")
                QTimer.singleShot(400, lambda b=button, oc=original_color: b.setStyleSheet(f"background-color: {oc.name()};"))
                break
    def handle_player_input(self, color):
        if len(self.player_sequence) < len(self.sequence):
            self.player_sequence.append(color)
            expected_color = self.sequence[len(self.player_sequence) - 1]
            if color.name != expected_color.name:
                self.game_over()
                return
            if len(self.player_sequence) == len(self.sequence):
                self.score += 1
                self.score_label.setText(f"Score: {self.score}")
                self.speed = max(200, self.speed - 50)  # Increase speed, minimum 200ms
                QTimer.singleShot(1000, self.next_round)

    def game_over_restart(self):
        self.start_button.setText("Start Game")
        self.start_button.setEnabled(True)
        
    def game_over(self):
        self.timer.stop()
        self.start_button.setText("Game Over! Click to Restart")
        self.start_button.setEnabled(True)
        self.start_button.show()
        self.is_game_over = True

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ColorRush()
    window.setWindowIcon(QIcon("gluglu.ico"))  # You can set a custom icon here
    window.show()
    sys.exit(app.exec())
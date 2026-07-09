from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QVBoxLayout
from random import randint

def show_winner():
    cub = randint(1,6)
    num.setText(str(cub))
    text.setText('Переможець')
    


app = QApplication ([])

win = QWidget()
win.setWindowTitle('Randomizer')
win.resize(400, 200)



text = QLabel('Натисність,щоб дізнатися переможця')
num = QLabel('?')
btn = QPushButton('Згенерувати')

v_line = QVBoxLayout()
v_line.addWidget(text, alignment = Qt.AlignCenter)
v_line.addWidget(num, alignment = Qt.AlignCenter)
v_line.addWidget(btn, alignment = Qt.AlignCenter)

win.setLayout(v_line)
btn.clicked.connect(show_winner)
win.show()
app.exec_()



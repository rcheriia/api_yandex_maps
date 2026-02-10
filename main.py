import sys
from PyQt6.QtGui import QPixmap
from PyQt6.QtWidgets import QApplication, QLabel, QMainWindow
from rquest import *

SCREEN_SIZE = [600, 400]
lon = "37.677751"
lat = "55.757718"
delta1 = "0.016457"
delta2 = "0.00619"

class Example(QMainWindow):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        resp(lon, lat, delta1, delta2)
        self.setGeometry(600, 400, *SCREEN_SIZE)
        self.setWindowTitle('Яндекс.Карты')
        self.pixmap = QPixmap('image1.png')
        self.image = QLabel(self)
        self.image.resize(600, 400)
        self.image.setPixmap(self.pixmap)


if __name__ == '__main__':
    lon, lat = input().split()
    delta1, delta2 = input().split()
    app = QApplication(sys.argv)
    ex = Example()
    ex.show()
    sys.exit(app.exec())
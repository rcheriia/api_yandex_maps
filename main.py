import sys
from PyQt6.QtGui import QPixmap
from PyQt6.QtWidgets import QApplication, QLabel, QMainWindow
from PyQt6.QtCore import Qt
from rquest import *

SCREEN_SIZE = [600, 400]
lon = 37.677751
lat = 55.757718
delta1 = 0.016457
delta2 = 0.00619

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

    def keyPressEvent(self, event):
        global delta1, delta2
        if event.key() == Qt.Key.PgUp:
            delta1 += 0.1
            delta2 += 0.1
            if delta1 > 21:
                delta1 = 21
            if delta2 > 21:
                delta2 = 21
        elif event.key() == Qt.Key.PgDown:
            delta1 -= 0.1
            delta2 -= 0.1
            if delta1 < 0.001:
                delta1 = 0.001
            if delta2 < 0.001:
                delta2 = 0.001
        resp(lon, lat, delta1, delta2)
        self.updateLabel()

    def updateLabel(self):
        self.pixmap2 = QPixmap('image1.png')
        self.image.setPixmap(self.pixmap2)


if __name__ == '__main__':
    lon, lat = map(float, input().split())
    delta1, delta2 = map(float, input().split())
    app = QApplication(sys.argv)
    ex = Example()
    ex.show()
    sys.exit(app.exec())
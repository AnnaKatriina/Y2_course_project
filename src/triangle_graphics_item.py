from PyQt5 import QtWidgets, QtGui, QtCore
from body_graphics_item import BodyGraphicsItem


class TriangleGraphicsItem(QtWidgets.QGraphicsPolygonItem, BodyGraphicsItem):

    def __init__(self, body, square_size):
        super().__init__(body, square_size)

    def constructShape(self):
        triangle = QtGui.QPolygonF()

        triangle.append(QtCore.QPointF(self.square_size / 2, 0))  # kärki
        triangle.append(QtCore.QPointF(0, self.square_size))  # vasen alakulma
        triangle.append(QtCore.QPointF(self.square_size, self.square_size))  # oikea alakulma
        triangle.append(QtCore.QPointF(self.square_size / 2, 0))  # Tip

        # Set this newly created polygon as this Item's polygon.
        self.setPolygon(triangle)
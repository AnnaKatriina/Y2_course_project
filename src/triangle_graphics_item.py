from PyQt5 import QtWidgets, QtGui, QtCore
from body_graphics_item import BodyGraphicsItem


class TriangleGraphicsItem(QtWidgets.QGraphicsPolygonItem, BodyGraphicsItem):

    """
    Piirtää kolmion muotoisen graphics itemin.
    """

    def __init__(self, body, square_size):
        super().__init__(body, square_size)

    def constructShape(self):
        triangle = QtGui.QPolygonF()

        triangle.append(QtCore.QPointF(self.square_size / 2, 0))    # Kärki
        triangle.append(QtCore.QPointF(0, self.square_size))        # Vasen alakulma
        triangle.append(QtCore.QPointF(self.square_size, self.square_size))  # Oikea alakulma
        triangle.append(QtCore.QPointF(self.square_size / 2, 0))    # Kärki

        # Asetetaan kolmio itemin polygoniksi:
        self.setPolygon(triangle)

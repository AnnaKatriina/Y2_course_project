from PyQt5 import QtWidgets, QtGui, QtCore
from body_graphics_item import BodyGraphicsItem


class CrossGraphicsItem(QtWidgets.QGraphicsPolygonItem, BodyGraphicsItem):

    """
    Piirtää ristin muotoisen GraphicsItemin.
    """

    def __init__(self, body, square_size):
        super().__init__(body, square_size)

    def constructShape(self):
        cross = QtGui.QPolygonF()

        # Lisätään pisteet myötäpäivään, alkaen oikeasta yläkulmasta:
        cross.append(QtCore.QPointF(self.square_size * 2 / 3, 0))
        # Oikea "sakara":
        cross.append(QtCore.QPointF(self.square_size * 2 / 3, self.square_size * 1 / 3))
        cross.append(QtCore.QPointF(self.square_size, self.square_size * 1 / 3))
        cross.append(QtCore.QPointF(self.square_size, self.square_size * 2 / 3))
        cross.append(QtCore.QPointF(self.square_size * 2 / 3, self.square_size * 2 / 3))
        # Alaspäin osoittava sakara
        cross.append(QtCore.QPointF(self.square_size * 2 / 3, self.square_size))
        cross.append(QtCore.QPointF(self.square_size * 1 / 3, self.square_size))
        cross.append(QtCore.QPointF(self.square_size * 1 / 3, self.square_size * 2 / 3))
        # Vasen sakara
        cross.append(QtCore.QPointF(0, self.square_size * 2 / 3))
        cross.append(QtCore.QPointF(0, self.square_size * 1 / 3))
        cross.append(QtCore.QPointF(self.square_size * 1 / 3, self.square_size * 1 / 3))
        # Ylin sakara
        cross.append(QtCore.QPointF(self.square_size * 1 / 3, 0))
        # Lopuksi lisätään aloituspiste
        cross.append(QtCore.QPointF(self.square_size * 2 / 3, 0))

        # Lisätään risti itemin polygoniksi
        self.setPolygon(cross)

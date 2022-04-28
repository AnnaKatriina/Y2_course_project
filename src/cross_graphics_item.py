from PyQt5 import QtWidgets, QtGui, QtCore
from body_graphics_item import BodyGraphicsItem


class CrossGraphicsItem(QtWidgets.QGraphicsPolygonItem, BodyGraphicsItem):

    def __init__(self, body, square_size):
        super().__init__(body, square_size)

    def constructShape(self):
        cross = QtGui.QPolygonF()

        # Lisätään pisteet myötäpäivään:
        cross.append(QtCore.QPointF(self.square_size * 2 / 3, 0))  # oikea yläkulma
        # oikea "sakara":
        cross.append(QtCore.QPointF(self.square_size * 2 / 3, self.square_size * 1 / 3))
        cross.append(QtCore.QPointF(self.square_size, self.square_size * 1 / 3))
        cross.append(QtCore.QPointF(self.square_size, self.square_size * 2 / 3))
        cross.append(QtCore.QPointF(self.square_size * 2 / 3, self.square_size * 2 / 3))
        # alaspäin osoittava sakara
        cross.append(QtCore.QPointF(self.square_size * 2 / 3, self.square_size))
        cross.append(QtCore.QPointF(self.square_size * 1 / 3, self.square_size))
        cross.append(QtCore.QPointF(self.square_size * 1 / 3, self.square_size * 2 / 3))
        # vasen sakara
        cross.append(QtCore.QPointF(0, self.square_size * 2 / 3))
        cross.append(QtCore.QPointF(0, self.square_size * 1 / 3))
        cross.append(QtCore.QPointF(self.square_size * 1 / 3, self.square_size * 1 / 3))
        # ylin sakara
        cross.append(QtCore.QPointF(self.square_size * 1 / 3, 0))
        # lopuksi lisätään aloituspiste
        cross.append(QtCore.QPointF(self.square_size * 2 / 3, 0))

        # Lisätään risti itemin polygoniksi
        self.setPolygon(cross)

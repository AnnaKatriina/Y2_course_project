from PyQt5 import QtWidgets
from body_graphics_item import BodyGraphicsItem


class RectangleGraphicsItem(QtWidgets.QGraphicsRectItem, BodyGraphicsItem):

    """
    Piirtää neliön muotoisen graphics itemin. Moniperinnän avulla saadaan helposti
    yksinkertainen tapa piirtää neliön muotoinen hahmo, jolla on BodyGraphicsItemin ominaisuudet.

    Metodeja etsitään ensin luokasta QGraphicsRectItem.
    """

    def __init__(self, body, square_size):
        super().__init__(body, square_size)

    def constructShape(self):
        self.setRect(0, 0, self.square_size, self.square_size)

from PyQt5 import QtWidgets, QtGui, QtCore


class BodyGraphicsItem(QtWidgets.QGraphicsEllipseItem):
    """
    Tämä luokka vastaa hahmojen piirtämisestä.
    """
    def __init__(self, body, square_size):
        super().__init__()

        self.body = body
        self.square_size = square_size

        brush = QtGui.QBrush(1)     # 1 tasaiselle täytölle
        self.setBrush(brush)


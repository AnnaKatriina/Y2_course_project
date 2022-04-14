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
        self.constructCircle()

    def constructCircle(self):
        """
        Hahmot kuvataan ympyröinä.
        """
        self.setRect(0, 0, self.square_size, self.square_size)

    def updateAll(self):
        """
        Updates the visual representation to correctly resemble the current
        location, direction and status of the parent robot.
        """
        self.updatePosition()
        # self.updateColor()

    def updatePosition(self):
        location = self.body.get_location()
        x = location.get_x()
        y = location.get_y()
        self.setPos(x * self.square_size, y * self.square_size)

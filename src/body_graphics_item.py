from PyQt5 import QtWidgets, QtGui


class BodyGraphicsItem(QtWidgets.QGraphicsEllipseItem):

    """
    Tämä luokka vastaa ympyrän muotoisten hahmojen piirtämisestä. Luokka sisältää metodit hahmojen paikan ja
    värin päivittämiseen simulaation edetessä. Muut hahmokuviot ovat tämän luokan alaluokkia.
    """

    def __init__(self, body, square_size):
        super().__init__()

        self.body = body
        self.square_size = square_size

        brush = QtGui.QBrush(1)     # 1 tasaiselle täytölle
        self.setBrush(brush)
        self.constructShape()

    def get_body(self):
        return self.body

    def constructShape(self):
        """
        Hahmot kuvataan ympyröinä.
        """
        self.setRect(0, 0, self.square_size, self.square_size)

    def updateAll(self):
        """
        Päivittää hahmon paikan ja värin vastaamaan body-objektin tilaa.
        """
        self.updatePosition()
        self.updateColor()

    def updatePosition(self):
        location = self.body.get_location()
        x = location.get_x()
        y = location.get_y()
        self.setPos(x * self.square_size, y * self.square_size)

    def updateColor(self):
        if self.body.is_vaxxed():
            color = QtGui.QColor(255, 255, 102)     # keltainen
            brush = QtGui.QBrush(color)
            self.setBrush(brush)
        elif self.body.is_contagious():
            color = QtGui.QColor(76, 153, 0)        # vihreä
            brush = QtGui.QBrush(color)
            self.setBrush(brush)
        elif self.body.is_infected():
            color = QtGui.QColor(153, 0, 76)        # tummanpunainen
            brush = QtGui.QBrush(color)
            self.setBrush(brush)
        elif self.body.is_healed():
            color = QtGui.QColor(153, 204, 255)     # vaaleansininen
            brush = QtGui.QBrush(color)
            self.setBrush(brush)
        else:                                       # Hahmo on altis taudille
            color = QtGui.QColor(0, 76, 153)        # sininen
            brush = QtGui.QBrush(color)
            self.setBrush(brush)

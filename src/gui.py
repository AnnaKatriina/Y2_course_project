from PyQt5 import QtWidgets, QtCore, QtGui


class GUI(QtWidgets.QMainWindow):

    def __init__(self):
        super().__init__()
        self.setCentralWidget(QtWidgets.QWidget())

        self.vertical = QtWidgets.QVBoxLayout()     # Valikko
        self.horizontal = QtWidgets.QHBoxLayout()   # Valikko ja View vierekkäin
        # Vertical layout is added inside the horizontal layout:
        self.horizontal.insertLayout(0, self.vertical)  # Valikossa napit ovat päällekkäin

        self.centralWidget().setLayout(self.horizontal)
        self.scene = None
        self.view = None
        self.init_window()
        self.init_buttons()

    def init_window(self):
        # setGeometry(left, top, width, height)
        self.setGeometry(100, 100, 1000, 800)
        self.setWindowTitle("Tartuntatautisimulaatio")
        self.show()

        self.scene = QtWidgets.QGraphicsScene()
        self.scene.setSceneRect(0, 0, 500, 500)

        self.view = QtWidgets.QGraphicsView(self.scene, self)
        self.view.adjustSize()
        self.view.show()
        self.horizontal.addWidget(self.view)

    def init_buttons(self):

        self.test_button = QtWidgets.QPushButton("Paina tästä")
        #self.test_button.clicked.connect(lambda: self.game.switch_item_type(0))
        self.vertical.addWidget(self.test_button)

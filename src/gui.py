from PyQt5 import QtWidgets, QtCore, QtGui
from body_graphics_item import BodyGraphicsItem


class GUI(QtWidgets.QMainWindow):

    def __init__(self, world, square_size):
        super().__init__()
        self.setCentralWidget(QtWidgets.QWidget())

        self.vertical = QtWidgets.QVBoxLayout()     # Valikko
        self.horizontal = QtWidgets.QHBoxLayout()   # Valikko ja View vierekkäin
        # Vertical layout is added inside the horizontal layout:
        self.horizontal.insertLayout(0, self.vertical)  # Valikossa napit ovat päällekkäin
        self.centralWidget().setLayout(self.horizontal)

        self.world = world
        self.square_size = square_size
        self.added_people = []
        self.added_graphics_items = []

        self.scene = None
        self.view = None
        self.init_window()
        self.init_buttons()

        self.add_world_grid_items()
        self.add_body_graphics_items()

        self.timer = QtCore.QTimer()
        self.timer.timeout.connect(self.update_all_people)
        self.timer.start(10)  # Millisekuntia

    def init_window(self):
        # setGeometry(left, top, width, height)
        self.setGeometry(100, 100, 1000, 900)
        self.setWindowTitle("Tartuntatautisimulaatio")
        self.show()

        self.scene = QtWidgets.QGraphicsScene()
        self.scene.setSceneRect(0, 0, 1000, 800)

        self.view = QtWidgets.QGraphicsView(self.scene, self)
        self.view.adjustSize()
        self.view.show()
        self.horizontal.addWidget(self.view)

    def init_buttons(self):

        self.test_button = QtWidgets.QPushButton("Uusi kierros")
        self.test_button.clicked.connect(self.world.one_round)
        self.vertical.addWidget(self.test_button)

    def add_world_grid_items(self):

        for i in range(self.world.get_width()):
            for j in range(self.world.get_height()):
                # lisää ruutu
                x = i * self.square_size
                y = j * self.square_size
                square = QtWidgets.QGraphicsRectItem(x, y, self.square_size, self.square_size)
                color = QtGui.QColor(245, 245, 245)
                brush = QtGui.QBrush(color)
                square.setBrush(brush)
                self.scene.addItem(square)

    def add_body_graphics_items(self):

        for body in self.world.people:
            if body not in self.added_people:
                graphic_item = BodyGraphicsItem(body, square_size=self.square_size)
                self.scene.addItem(graphic_item)
                self.added_people.append(body)
                self.added_graphics_items.append(graphic_item)

    def get_graphics_items(self):
        return self.added_graphics_items

    def update_all_people(self):
        for item in self.get_graphics_items():
            item.updateAll()

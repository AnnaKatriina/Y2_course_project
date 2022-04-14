import sys

from gui import GUI
from PyQt5.QtWidgets import QApplication

from disease import Disease
from world import World
from body import Body
from careless import Careless
from direction import Direction
from coordinates import Coordinates


def main():
    disease = Disease(incubation_period=1, contag_period=3, infect_prob=50, case_fatality_rate=50)
    world = World(disease, 15, 15)

    first_location = Coordinates(0, 0)
    first_body = Body(42)
    first_brain = Careless(first_body, 42)
    first_body.set_brain(first_brain)
    world.add_person(first_body, first_location, Direction.SOUTH)

    global app
    app = QApplication(sys.argv)
    gui = GUI(world, 50)


    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
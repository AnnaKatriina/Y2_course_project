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
    disease = Disease(incubation_period=4*6, contag_period=7*6, infect_prob=80, case_fatality_rate=3)
    world = World(disease, 20, 20, 72)

    #first_location = Coordinates(0, 0)
    #first_body = Body(42)
    #first_brain = Careless(first_body, 42)
    #first_body.set_brain(first_brain)
    #world.add_person(first_body, first_location, Direction.SOUTH)

    #second_location = Coordinates(1, 2)
    #second_body = Body(52)
    #second_brain = Careless(second_body, 52)
    #second_body.set_brain(second_brain)
    #world.add_person(second_body, second_location, Direction.WEST)
    #second_body.infect()

    # Testaamista varten: hahmot ovat vierekkäisissä ruuduissa, kun kierroksia on kulunut kolme

    global app
    app = QApplication(sys.argv)
    gui = GUI(world, 40)

    sys.exit(app.exec_())


if __name__ == "__main__":
    main()

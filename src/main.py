import sys

from gui import GUI
from PyQt5.QtWidgets import QApplication
from disease import Disease
from world import World


def main():
    disease = Disease(incubation_period=4*6, contag_period=7*6, infect_prob=80, case_fatality_rate=3)
    world = World(disease, 20, 20, 72)

    global app
    app = QApplication(sys.argv)
    gui = GUI(world, 40)

    sys.exit(app.exec_())


if __name__ == "__main__":
    main()

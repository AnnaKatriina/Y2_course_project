import unittest

from disease import Disease
from world import World
from body import Body
from careless import Careless
from direction import Direction
from coordinates import Coordinates


class Test(unittest.TestCase):

    def setUp(self):
        # Alustetaan sairaus:
        disease = Disease(incubation_period=1, contag_period=3, infect_prob=50,
                          case_fatality_rate=50)

        self.test_world = World(disease)

        first_location = Coordinates(0, 0)
        first_body = Body(42)
        first_brain = Careless(first_body, 42)
        first_body.set_brain(first_brain)
        self.test_world.add_person(first_body, first_location, Direction.SOUTH)

    def test_get_adjacent(self):
        """
        Testaa, että get_adjacent palauttaa vain positiivisia koordinaatteja,
        ja että se palauttaa oikeat koordinaatit, kun ollaan kartan vasemmassa yläkulmassa.
        """
        coordinates = Coordinates(0, 0)
        adjacent_list = coordinates.get_adjacent(1)
        expected_list = [Coordinates(1, 0), Coordinates(0, 1), Coordinates(1, 1)]
        adjacent_strings = []
        expected_strings = []

        for coord in adjacent_list:
            string = coord.__str__()
            adjacent_strings.append(string)

        for coord in expected_list:
            string = coord.__str__()
            expected_strings.append(string)

        self.assertCountEqual(adjacent_strings, expected_strings)


if __name__ == "__main__":
    unittest.main()

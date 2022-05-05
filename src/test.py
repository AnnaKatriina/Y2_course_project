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

        self.test_world = World(disease, 15, 15, 72)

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

    def test_get_square(self):
        """
        Get_squaren tulee palauttaa False, jos koordinaatit ylittyvät (ei ota huomioon neg. koordinaatteja)
        Maailman koko on 15x15 ruutua, joten oikean alakulman koordinaatit ovat (14, 14)
        """
        location = Coordinates(14, 15)
        location2 = Coordinates(16, 12)
        self.assertFalse(self.test_world.get_square(location))
        self.assertFalse(self.test_world.get_square(location2))

    def test_contains(self):
        """
        Metodi contains_coordinates tarkistaa, ovatko koordinaatit maailmassa.
        Negatiiviset koordinaatit ovat maailman ulkopuolella, joten contains_coordinates-metodin
        täytyy tarkistaa, ettei listaa yritetä indeksoida negatiivisilla arvoilla.

        """
        location = Coordinates(-3, -4)
        next_location = Coordinates(15, 13)
        self.assertFalse(self.test_world.contains_coordinates(location))
        self.assertFalse(self.test_world.contains_coordinates(next_location))

    def test_one_round(self):
        """
        Tilanne, jossa maailmassa on vain infected/healed/vaccinated hahmoja, jolloin simulaation ei pitäisi jatkua
        ja one_roundin pitäisi palauttaa False.
        """
        self.test_world.reset_people()
        self.test_world.reset_squares()

        location1 = Coordinates(0, 0)
        body1 = Body(42)
        brain1 = Careless(body1, 44)
        body1.set_brain(brain1)
        self.test_world.add_person(body1, location1, Direction.SOUTH)
        body1.infected = True

        location2 = Coordinates(5, 5)
        body2 = Body(45)
        brain2 = Careless(body1, 44)
        body2.set_brain(brain2)
        self.test_world.add_person(body2, location2, Direction.SOUTH)
        body2.healed = True

        location3 = Coordinates(6, 6)
        body3 = Body(49)
        brain3 = Careless(body1, 56)
        body3.set_brain(brain3)
        self.test_world.add_person(body3, location3, Direction.SOUTH)
        body3.vaxxed = True

        self.assertFalse(self.test_world.one_round())

    def test_neighboring(self):
        """
        Tilanne, jossa hahmot ovat vierekkäin ja voivat vuorovaikuttaa keskenään.
        """

        self.test_world.reset_people()
        self.test_world.reset_squares()

        first_location = Coordinates(0, 0)
        first_body = Body(42)
        first_brain = Careless(first_body, 42)
        first_body.set_brain(first_brain)
        self.test_world.add_person(first_body, first_location, Direction.SOUTH)

        second_location = Coordinates(1, 2)
        second_body = Body(52)
        second_brain = Careless(second_body, 52)
        second_body.set_brain(second_brain)
        self.test_world.add_person(second_body, second_location, Direction.WEST)
        second_body.infected = True

        # Hahmot ovat vierekkäisissä ruuduissa, kun kierroksia on kulunut kolme
        self.test_world.one_round()
        self.test_world.one_round()
        self.test_world.one_round()

        self.assertTrue(first_body.get_location().is_neighboring(second_body.get_location()))

    def test_infect(self):
        """
        Testaa Bodyn infect-metodia. Jos sairauden tarttumistodennäköisyys on 100,
        hahmon pitäisi sairastua aina, kun infect() suoritetaan.
        """
        self.test_world.reset_people()
        self.test_world.reset_squares()

        self.test_world.disease.infect_prob = 100

        first_location = Coordinates(0, 0)
        first_body = Body(42)
        first_brain = Careless(first_body, 42)
        first_body.set_brain(first_brain)
        self.test_world.add_person(first_body, first_location, Direction.SOUTH)

        second_location = Coordinates(1, 2)
        second_body = Body(99)
        second_brain = Careless(second_body, 75)
        second_body.set_brain(second_brain)
        self.test_world.add_person(second_body, second_location, Direction.WEST)

        first_body.infect()
        second_body.infect()

        self.assertTrue(first_body.is_infected())
        self.assertTrue(first_body.is_infected())


if __name__ == "__main__":
    unittest.main()

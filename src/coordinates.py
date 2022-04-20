from direction import Direction


class Coordinates:

    """
    Koordinaatit aina >= 0
    """

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def get_x(self):
        return self.x

    def get_y(self):
        return self.y

    def get_coords_in_direction(self, distance, direction):
        """
        Palauttaa koordinaatit, jotka ovat tietyllä etäisyydellä (distance)
        tietyssä suunnassa (direction).

        Distance ilmoitettava ruuduissa (int)
        """
        old_x = self.get_x()
        old_y = self.get_y()
        distance_step_x = Direction.get_distance_step_x(direction)
        distance_step_y = Direction.get_distance_step_y(direction)
        new_coords = Coordinates(old_x+distance_step_x * distance, old_y+distance_step_y * distance)
        return new_coords    # huom. new_coords voi sisältää negatiivisia arvoja

    def get_adjacent(self, distance):
        """
        distance: ruutujen määrä (int, > 0)
        Palauttaa listan joka sisältää kaikki koordinaatit, jotka ovat vähintään distance etäisyydellä näistä koordinaateista
        Listassa ei pitäisi olla negatiivisia koordinaatteja.
        """

        adjacent_coords = []

        # Lisätään koordinaatit listaan järjestyksessä niin, että edetään riveittäin "keskeltä" ylös ja alas
        # x pysyy samana, lisää koordinaatit jotka ovat samassa sarakkeessa:

        for i in range(1, distance+1):
            new_coords = Coordinates(self.get_x(), self.get_y() + i)
            adjacent_coords.append(new_coords)
        for i in range(1, distance+1):
            if self.get_y() - i >= 0:
                new_coords = Coordinates(self.get_x(), self.get_y() - i)
                adjacent_coords.append(new_coords)

        # y pysyy samana, x vaihtuu
        # Lisää koordinaatit jotka ovat samassa rivissä:

        for i in range(1, distance+1):
            new_coords = Coordinates(self.get_x() + i, self.get_y())
            adjacent_coords.append(new_coords)
        for i in range(1, distance+1):
            if self.get_x()-i >= 0:
                new_coords = Coordinates(self.get_x()-i, self.get_y())
                adjacent_coords.append(new_coords)

        # y suurenee, eli rivit alkup. koord. alapuolelta

        for i in range(1, distance+1):
            new_y = self.get_y() + i
            for j in range(1, distance+1):
                new_coords = Coordinates(self.get_x() + j, new_y)
                adjacent_coords.append(new_coords)
            for j in range(1, distance+1):
                if self.get_x()-j >= 0:
                    new_coords = Coordinates(self.get_x()-j, new_y)
                    adjacent_coords.append(new_coords)

        # y pienenee, eli rivit alkup. koord. yläpuolelta

        for i in range(1, distance+1):
            if self.get_y() - i >= 0:
                new_y = self.get_y() - i
                for j in range(1, distance+1):
                    new_coords = Coordinates(self.get_x() + j, new_y)
                    adjacent_coords.append(new_coords)
                for j in range(1, distance+1):
                    if self.get_x()-j >= 0:
                        new_coords = Coordinates(self.get_x()-j, new_y)
                        adjacent_coords.append(new_coords)

        # Palautetaan lista, joka sisältää viereiset koordinaatit (ei alkuperäisiä koordinaatteja)
        return adjacent_coords

    @staticmethod
    def get_all_coords(world_height, world_width):
        """
        Palauttaa listan, joka sisältää kaikki maailman koordinaatit.
        """
        coordinates_list = []
        for i in range(world_height):
            for j in range(world_width):
                coord = Coordinates(j, i)
                coordinates_list.append(coord)
        return coordinates_list

    def __str__(self):
        """
        Testausta varten.
        Palauttaa koordinaatit tekstinä muodossa (x, y).
        """
        return '({:.0f}, {:.0f})'.format(self.get_x(), self.get_y())



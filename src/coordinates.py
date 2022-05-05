import math

from direction import Direction


class Coordinates:

    """
    Koordinaatit kuvaavat sijaintia kaksiuloitteisessa ruudukossa.
    Metodeissa on tarkistettava, että koordinaattien x >= 0 ja y >= 0.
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
        return new_coords    # Huom. new_coords voi sisältää negatiivisia arvoja

    def get_nearby_in_section(self, distance, direction):

        """
        Palauttaa listan kaikista koordinaateista annetussa suunnassa olevassa lohkossa.
        Lista ei sisällä negatiivisia koordinaatteja.
        """

        coords_in_section = []
        if direction == Direction.SOUTH:
            # y suurenee, eli alkuperäisten koordinaattien rivi ja rivit niiden alapuolelta:
            for i in range(0, distance + 1):
                new_y = self.get_y() + i
                # Lisätään ensin samassa sarakkeessa ja sen oikealla puolella olevat koordinaatit:
                for j in range(0, distance + 1):
                    new_coords = Coordinates(self.get_x() + j, new_y)
                    coords_in_section.append(new_coords)
                # Jotta samaa saraketta ei lisättäisi kahta kertaa,
                # lisätään alkup. koord. sarakkeen vasemmalla puolella olevat koordinaatit:
                for j in range(1, distance + 1):
                    if self.get_x() - j >= 0:
                        new_coords = Coordinates(self.get_x() - j, new_y)
                        coords_in_section.append(new_coords)

        if direction == Direction.NORTH:
            # y pienenee, eli alkuperäisen koordinaattien rivi ja rivit alkup. koord. yläpuolelta:
            for i in range(0, distance + 1):
                if self.get_y() - i >= 0:
                    new_y = self.get_y() - i
                    for j in range(0, distance + 1):
                        new_coords = Coordinates(self.get_x() + j, new_y)
                        coords_in_section.append(new_coords)
                    for j in range(1, distance + 1):
                        if self.get_x() - j >= 0:
                            new_coords = Coordinates(self.get_x() - j, new_y)
                            coords_in_section.append(new_coords)

        if direction == Direction.WEST:
            # x pienenee, eli alkuperäisten koordinaattien saraje ja sarakkeet alkup. koord. vasemmalta puolelta:
            for i in range(0, distance + 1):
                if self.get_x() - i >= 0:
                    new_x = self.get_x() - i
                    for j in range(0, distance + 1):
                        new_coords = Coordinates(new_x, self.get_y() + j)
                        coords_in_section.append(new_coords)
                    for j in range(1, distance + 1):
                        if self.get_y() - j >= 0:
                            new_coords = Coordinates(new_x, self.get_y() - j)
                            coords_in_section.append(new_coords)

        if direction == Direction.EAST:
            # x suurenee, eli alkuperäisten koordinaattien sarake ja sarakkeet niiden oikealta puolelta:
            for i in range(0, distance + 1):
                new_x = self.get_x() + i
                for j in range(0, distance + 1):
                    new_coords = Coordinates(new_x, self.get_y() + j)
                    coords_in_section.append(new_coords)
                for j in range(1, distance + 1):
                    if self.get_y() - j >= 0:
                        new_coords = Coordinates(new_x, self.get_y() - j)
                        coords_in_section.append(new_coords)

        return coords_in_section

    def get_adjacent(self, distance):

        """
        distance: ruutujen määrä (int, > 0)
        Palauttaa listan joka sisältää kaikki koordinaatit, jotka ovat enintään distance etäisyydellä näistä
        koordinaateista. Lista ei sisällä negatiivisia koordinaatteja.

        Huom. kuvaavampi nimi metodille olisi get_nearby, sillä se etsii koordinaatteja myös muualta kuin
        viereisistä ruuduista.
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

        # Palautetaan lista, joka sisältää lähellä olevat koordinaatit (ei alkuperäisiä koordinaatteja)
        return adjacent_coords

    def is_neighboring(self, coordinates):
        """
        Tarkistaa, ovatko koordinaatit "naapureita" eli vierekkäisissä ruuduissa (eli voivatko niissä olevat
        hahmot vuorovaikuttaa keskenään)
        """
        body_x = self.get_x()
        body_y = self.get_y()
        neighbor_x = coordinates.get_x()
        neighbor_y = coordinates.get_y()
        if body_x == neighbor_x and (body_y == neighbor_y-1 or body_y == neighbor_y+1):
            return True
        elif body_x == neighbor_x + 1 and (body_y == neighbor_y or body_y == neighbor_y-1 or body_y == neighbor_y+1):
            return True
        elif body_x == neighbor_x - 1 and (body_y == neighbor_y or body_y == neighbor_y - 1 or body_y == neighbor_y + 1):
            return True
        else:
            return False

    def get_distance_to(self, coordinates):
        """
        Palauttaa etäisyyden (float) annettuihin koordinaatteihin.
        """
        body_xy = [self.get_x(), self.get_y()]
        other_xy = [coordinates.get_x(), coordinates.get_y()]
        distance = math.dist(body_xy, other_xy)
        return distance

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

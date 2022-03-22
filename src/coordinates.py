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

    def get_adjacent(self, distance):
        # Palauttaa kaikki koordinaatit, jotka ovat vähintään distance etäisyydellä näistä koordinaateista
        # Distance ilmoitettava ruuduissa (int, > 0)
        adjacent_coords = []
        # Muodostetaan koordinaatit järjestyksessä niin, että edetään riveittäin "keskeltä" ylös ja alas:
        # x pysyy samana, eli edetään samassa sarakkeessa kuin alkuperäiset koordinaatit:
        for i in range(1, distance+1):
            new_coords = Coordinates(self.get_x(), self.get_y() + i)
            adjacent_coords.append(new_coords)
        for i in range(1, distance+1):
            if self.get_y() - i >= 0:
                new_coords = Coordinates(self.get_x(), self.get_y() - i)
                adjacent_coords.append(new_coords)
        # y ei vaihdu, x vaihtuu:
        # Eli sama rivi, jossa alkuperäiset koordinaatit
        for i in range(1, distance+1):
            new_coords = Coordinates(self.get_x() + i, self.get_y())
            adjacent_coords.append(new_coords)
        for i in range(1, distance+1):
            if self.get_x()-i >= 0:
                new_coords = Coordinates(self.get_x()-i, self.get_y())
                adjacent_coords.append(new_coords)
        # y suurenee, eli rivit alkup. koord. alapuolella
        for i in range(1, distance+1):
            new_y = self.get_y() + i
            for j in range(1, distance+1):
                new_coords = Coordinates(self.get_x() + j, new_y)
                adjacent_coords.append(new_coords)
            for j in range(1, distance+1):
                if self.get_x()-j >= 0:
                    new_coords = Coordinates(self.get_x()-j, new_y)
                    adjacent_coords.append(new_coords)
        # y pienenee, eli rivit alkup. koord. yläpuolella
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

        return adjacent_coords



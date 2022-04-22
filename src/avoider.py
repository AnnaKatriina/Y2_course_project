from brain import Brain
from direction import Direction


class Avoider(Brain):
    """
    Välttelijä yrittää pysyä aina vähintään 3 ruudun (aivastustartuntaetäisyys on 2 ruutua)
    päässä hahmosta, joka on tartuttava. Toteutetaan tämä algoritmilla, joka ensin tarkistaa,
    onko tietyllä etäisyydellä x- tai y- suunnassa tartuttavia hahmoja.

    Jos esimerkiksi x-suunnassa on tartuttava hahmo, välttelijä yrittää siirtyä x-suunnassa toiseen suuntaan.
    Jos tällä tavalla hahmo siirtyisi lähemmäs tai yhtä lähelle tartuttavaa hahmoa, se jää paikalleen.

    Toteutetaan tämä algoritmilla, joka ensin tarkistaa, onko tietyllä etäisyydellä x- tai y-suunnassa
    tartuttavia hahmoja. Jos esimerkiksi x-suunnassa on tartuttava hahmo, hahmotyyppi 1 yrittää siirtyä
    x-suunnassa toiseen suuntaan. Jos tällä tavalla hahmo siirtyisi lähemmäs tai yhtä lähelle tartuttavaa hahmoa,
    se jää paikalleen.

    Välttelijä näkee neljän ruudun päähän.

    """
    def __init__(self, body):
        super().__init__(body)

    def move_body(self):
        # If not determine_direction():
        # liiku samaan suuntaan kuin aiemmin tai käänny
        # Tai: pysy paikallaan?
        next_direction = self.determine_direction()
        if next_direction:
            self.body.move(next_direction)

    def get_nearby_infected(self):
        """
        Palauttaa listan 3x3 kokoisen neliön sisällä olevista sairaista hahmoista.

        Huom. lista voi olla myös tyhjä, jos neliön sisällä ei ole sairastuneita hahmoja.
        """
        coordinates_list = self.body.get_location().get_adjacent(3)
        infected_list = []
        for location in coordinates_list:
            if self.body.world.contains_coordinates(location):
                square = self.body.world.get_square(location)
                if not square.is_empty():
                    person = square.get_body()
                    if person.is_infected():
                        infected_list.append(person)
        return infected_list

    def determine_direction(self):
        best_distance = 0
        new_direction = None
        current_location = self.body.get_location()
        infected_list = self.get_nearby_infected()
        if not infected_list:
            return None
        # Jos lista on tyhjä, hahmo yrittää liikkua samaan suuntaan kuin mihin se oli aiemmin menossa
        for direction in Direction.get_direction_list():
            # laske summa etäisyyksistä kaikkiin 3x3 neliön sisällä oleviin hahmoihin
            new_location = current_location.get_coords_in_direction(1, direction)
            distance_sum = 0
            for person in infected_list:
                infected_location = person.get_location()
                distance_sum += new_location.get_distance_to(infected_location)
            if distance_sum > best_distance:
                # Jos etäisyys on suurempi kuin edellisessä parhaassa suunnassa, valitaan tämä suunta
                best_distance = distance_sum
                new_direction = direction
        return new_direction

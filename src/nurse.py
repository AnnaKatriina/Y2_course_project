import math

from brain import Brain
from direction import Direction


class Nurse(Brain):
    """
    Nurse-hahmo etsii alttiita hahmoja ja rokottaa niitä, tehden hahmot immuuneiksi sairaudelle.

    Hahmo liikkuu enintään yhden ruudun verran kierroksen aikana.

    Hahmo ei voi siirtyä samaan ruutuun toisen hahmon kanssa. Jos se yrittää siirtyä varattuun ruutuun,
    se jää paikalleen.
    """
    def __init__(self, body):
        super().__init__(body)
        self.target = None

    def get_target(self):
        return self.target

    def move_body(self):
        #direction_list = Direction.get_direction_list()
        #new_direction = self.random.choice(direction_list)
        #self.body.move(1, new_direction)
        location = self.body.get_location()
        new_direction = self.determine_direction(location)
        if new_direction:
            self.body.move(new_direction)
        """
        Hahmotyyppi 3 etsii lähimmän alttiin hahmon laskemalla etäisyydet x- ja y-suunnassa ja valitsemalla
        lyhyimmän. Sen jälkeen se laskee etäisyyden kohteeseensa x- ja y-suunnissa, ja suurempi etäisyys x- tai 
        ysuunnassa vähenee yhdellä. Jos kumpikin etäisyys on sama, hahmotyyppi 3 liikkuu x-suunnassa. Jos kohde
        muuttuu tartuttavaksi ennen kuin hahmotyyppi 3 ehtii sen viereiseen ruutuun, hahmotyyppi 3 etsii uuden
        kohteen. Kun hahmotyyppi 3 on päässyt viereiseen ruutuun ja toisen hahmon rokotettu-status on
        muutettu, hahmotyyppi 3 etsii uuden kohteen. 
        
        Hoitaja "näkee" 4 ruudun päähän.
        
        """
    def get_new_target(self):
        # Haetaan koordinaatit ensin yhden ruudun päässä hahmosta, jota aivot ohjaavat:
        i = 1
        while i < 5:
            coordinates_list = self.body.location.get_adjacent(i)
            for coord in coordinates_list:
                if self.body.world.contains_coordinates(coord):
                    square = self.body.world.get_square(coord)
                    if not square.is_empty():
                        target = square.get_body()
                        if not target.is_infected() and not self.is_vaxxed() and not self.is_healed():
                            # target found, set target
                            self.target = target
                            return True
            # Uusi kierros i+1 ruudun päässä hahmosta, jos kohdetta ei löytynyt:
            i += 1
        # jos kohdetta ei löytynyt, return False
        return False

    def determine_direction(self, current_location):
        target_location = self.get_target().get_location()
        if target_location is not None and current_location is not None:
            distance_x = target_location.get_x() - current_location.get_x()
            distance_y = target_location.get_y() - current_location.get_y()
            if math.fabs(distance_x) >= math.fabs(distance_y):
                if distance_x > 1:
                    return Direction.EAST
                elif distance_x < -1:
                    return Direction.WEST
            else:
                if distance_y > 1:
                    return Direction.SOUTH
                elif distance_y < -1:
                    return Direction.NORTH
        return None

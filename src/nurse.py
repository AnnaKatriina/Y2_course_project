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

    def move_body(self):
        pass
        #direction_list = Direction.get_direction_list()
        #new_direction = self.random.choice(direction_list)
        #self.body.move(1, new_direction)
        """
        Hahmotyyppi 3 etsii lähimmän alttiin hahmon laskemalla etäisyydet x- ja y-suunnassa ja valitsemalla
        lyhyimmän. Sen jälkeen se laskee etäisyyden kohteeseensa x- ja y-suunnissa, ja suurempi etäisyys x- tai 
        ysuunnassa vähenee yhdellä. Jos kumpikin etäisyys on sama, hahmotyyppi 3 liikkuu x-suunnassa. Jos kohde
        muuttuu tartuttavaksi ennen kuin hahmotyyppi 3 ehtii sen viereiseen ruutuun, hahmotyyppi 3 etsii uuden
        kohteen. Kun hahmotyyppi 3 on päässyt viereiseen ruutuun ja toisen hahmon rokotettu-status on
        muutettu, hahmotyyppi 3 etsii uuden kohteen. 
        
        Hoitaja "näkee" 4 ruudun päähän.
        
        """
    def get_target(self):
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

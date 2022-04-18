from square import Square


class World:

    def __init__(self, disease, width, height):
        # Maailman korkeus ja leveys ovat vakioita
        # Ilmoitetaan ruutujen määränä
        self.width = width
        self.height = height
        # Alustetaan maailman ruudut kaksiuloitteisena listana:
        self.squares = [[Square() for j in range(self.height)] for i in range(self.width)]
        self.people = []            # maailmassa olevat hahmot
        self.turn = 0               # indeksi, joka määrää minkä hahmon on "vuoro" liikkua
        self.disease = disease    # simulaation sairaus, Disease-olio

    def get_width(self):
        return self.width

    def get_height(self):
        return self.height

    def get_square(self, location):
        """
        location: Coordinates
        Palauttaa ruudun jos se löytyy, muuten palauttaa None
        """
        try:
            x = location.get_x()
            y = location.get_y()
            return self.squares[x][y]
        except IndexError:
            return None

    def contains_coordinates(self, coordinates):
        """
        Tarkistaa, että annetut koordinaatit ovat maailmassa.

        Tarkistaa, ettei squares-listasta yritetä etsiä ruutuja negatiivisilla indekseillä.
        """
        x = coordinates.get_x()
        y = coordinates.get_y()
        if x >= 0 and y >= 0 and self.get_square(coordinates):
            return True
        else:
            return False

    def add_person(self, body, location, facing):
        if body.set_world(self, location, facing):
            self.people.append(body)
            self.get_square(location).add_body(body) # se, onko ruutu vapaana, tarkistetaan set_worldissa
        else:
            return False

    def remove_person(self, body):
        """
        Henkilö poistetaan simulaatiosta, jos tämä on saanut taudin ja menehtynyt.
        """
        self.people.remove(body)

    def one_round(self):
        """
        Metodi käy kaikki maailman hahmot läpi kerran ja ajaa niiden step-metodin.
        """
        n_people = len(self.people)
        i = 0
        while i < n_people:
            if not self.people[i].step():
                # Hahmo indeksillä i on poistettu maailmasta
                n_people -= 1
            else:
                i += 1
        # Palautusarvo, joka kertoo jatkuuko simulaatio (tartuttavia jäljellä) vai ei
        # (kaikki saaneet taudin/ei tartuttavia jäljellä)?

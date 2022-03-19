from square import Square
from disease import Disease


class World:

    def __init__(self, disease):
        # Maailman korkeus ja leveys ovat vakioita
        # Ilmoitetaan ruutujen määränä
        self.width = 15
        self.height = 15
        # Alustetaan maailman ruudut kaksiuloitteisena listana:
        self.squares = [[Square() for j in range(self.height)] for i in range(self.width)]
        self.people = []            # maailmassa olevat hahmot
        self.turn = 0               # indeksi, joka määrää minkä hahmon on "vuoro" liikkua
        self.disease = disease    # simulaation sairaus, Disease-olio

    def get_square(self, location):
        x = location.get_x()
        y = location.get_y()
        return self.squares[x][y]

    def add_person(self, body, location, facing):
        if body.set_world(self, location, facing):
            self.people.append(body)
            self.get_square(location).add_body(body) # se, onko ruutu vapaana, tarkistetaan set_worldissa
        else:
            return False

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

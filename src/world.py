import random

from square import Square
from coordinates import Coordinates
from direction import Direction
from body import Body
from careless import Careless
from nurse import Nurse
from avoider import Avoider
from partier import Partier


class World:

    def __init__(self, disease, width, height, seed):
        # Maailman korkeus ja leveys ilmoitetaan ruutujen määränä
        self.width = width
        self.height = height
        # Alustetaan maailman ruudut kaksiuloitteisena listana:
        self.squares = [[Square() for j in range(self.height)] for i in range(self.width)]
        self.people = []            # maailmassa olevat hahmot
        self.disease = disease    # simulaation sairaus, Disease-olio

        self.removed_people = []
        self.number_removed = 0

        self.header_saved = False
        self.simulation_round = 0

        self.random = random.Random(seed)

    def set_random_seed(self, seed):
        self.random = random.Random(seed)

    def get_width(self):
        return self.width

    def get_height(self):
        return self.height

    def get_people(self):
        return self.people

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

    def reset_squares(self):
        """
        Tyhjentää kaikki maailman ruudut. Käytettävä vain, kun simulaatio aloitetaan uudestaan.
        """
        self.squares = [[Square() for j in range(self.height)] for i in range(self.width)]

    def reset_people(self):
        """
        Poistaa kaikki maailman hahmot. Käytettävä vain, kun simulaatio aloitetaan uudestaan.
        """
        self.people = []

    def get_removed_people(self):
        return self.removed_people

    def reset_removed_people(self):
        self.removed_people = []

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

    def add_several_people(self, careless_number, nurse_number, avoider_number, partier_number):
        """
        Alustaa simulaatioon useita hahmoja satunnaisiin sijainteihin.
        """
        #seed = 72   # vaihtoehto: käyttäjän määrittämä seed?
        #random.seed(seed)
        coords_list = Coordinates.get_all_coords(self.height, self.width)
        for i in range(careless_number):
            coordinates = self.random.choice(coords_list)
            coords_list.remove(coordinates)
            body = Body(i+42)
            brain = Careless(body, i+42)
            body.set_brain(brain)
            self.add_person(body, coordinates, Direction.SOUTH)
            # body.infect()   toimii vasta kun body on lisätty worldiin!!
        for j in range(nurse_number):
            coordinates = self.random.choice(coords_list)
            coords_list.remove(coordinates)
            body = Body(j + 32)
            brain = Nurse(body, j + 32)
            body.set_brain(brain)
            self.add_person(body, coordinates, Direction.SOUTH)
        for k in range(avoider_number):
            coordinates = self.random.choice(coords_list)
            coords_list.remove(coordinates)
            body = Body(k + 52)
            brain = Avoider(body)
            body.set_brain(brain)
            self.add_person(body, coordinates, Direction.SOUTH)
        for k in range(partier_number):
            coordinates = self.random.choice(coords_list)
            coords_list.remove(coordinates)
            body = Body(k + 62)
            brain = Partier(body)
            body.set_brain(brain)
            self.add_person(body, coordinates, Direction.SOUTH)

    def infect_several_people(self, number_infected):
        """
        Käytetään simulaation alustuksessa. Käyttäjä antaa määrän, ja metodi valitsee satunnaisesti maailmasta
        hahmot, jotka sairastuvat.
        """
        #seed = 72   # vaihtoehto: käyttäjän määrittämä seed??
        #random.seed(seed)
        i = 0
        people_list = self.get_people()
        # Estetään ohjelman joutuminen ikuiseen looppiin:
        if len(people_list) < number_infected:
            number_infected = len(people_list)
        while i < number_infected:
            person = self.random.choice(people_list)
            while person.is_infected():
                person = self.random.choice(people_list)
            person.infected = True
            i += 1

    def remove_person(self, body):
        """
        Henkilö poistetaan simulaatiosta, jos tämä on saanut taudin ja menehtynyt.

        Hahmo lisätään listaan removed_people yhden kierroksen ajaksi, jonka jälkeen lista tyhjennetään
        gui:n remove_graphics_items-metodin kautta.

        removed_people sisältää siis tällä kierroksella poistetut hahmot.

        number_removed kertoo kaikkien kierrosten aikana poistettujen hahmojen lukumäärän.
        """
        self.number_removed += 1
        self.removed_people.append(body)
        self.people.remove(body)

    def one_round(self):
        """
        Metodi käy kaikki maailman hahmot läpi kerran ja ajaa niiden step-metodin.

        Metodi tarkistaa, jatkuuko simulaatio vai loppuuko se.
        Ehdot:  Simulaatio loppuu, kun joko kaikki simulaation henkilöt ovat saaneet taudin,
        kaikki simulaation henkilöt ovat saaneet rokotteen tai
        simulaatiossa ei ole jäljellä enää yhtään tartuttavaa henkilöä.

        Palautusarvot: simulaatio jatkuu -> True
        Simulaatio loppuu -> False
        """
        self.simulation_round += 1
        n_people = len(self.people)
        i = 0
        while i < n_people:
            if not self.people[i].step():
                # Hahmo indeksillä i on poistettu maailmasta
                n_people -= 1
            else:
                i += 1

        # Palautusarvo, joka kertoo jatkuuko simulaatio (tartuttavia jäljellä) vai ei
        # (kaikki saaneet taudin/ei tartuttavia jäljellä)
        # Onko simulaatiossa jäljellä sairastuneita henkilöitä?
        infected_found = False
        for person in self.people:
            if person.is_infected():
                infected_found = True
                break
        # Jos on, tarkistaa ovatko kaikki hahmot joko infected, healed tai vaccinated, jolloin simulaatio ei jatku,
        # vaikka sairastuneita on simulaatiossa
        if infected_found:
            for person in self.people:
                if not person.is_infected() and not person.is_healed() and not person.is_vaxxed():
                    # Löytyi hahmo, joka voi vielä saada taudin -> simulaatio jatkuu
                    return True
            return False
        else:
            # sairastuneita ei löytynyt -> simulaatio päättyy
            return False

    def save_stats(self):
        """
        Tallentaa simulaation tiedot joka kierrokselta .csv-tiedostoon. Tiedosto tyhjennetään
        ennen kuin siihen kirjoitetaan tietoja. Käyttäjän niin halutessa tiedot tallennetaan käyttäjän valitsemaan
        toiseen tiedostoon.

        tartuntatautisimulaatio_stats_storage.csv: tiedosto, joka tallentaa aina kuluvan simulaation tiedot kierroksittain.
        Aloitettaessa uusi simulaatio tiedosto tyhjennetään.
        """
        with open('./saved_files/tartuntatautisimulaatio_stats_storage.csv', 'a', encoding='UTF8', newline='') as file:
            if not self.header_saved:
                header = ['kierros', 'sairastuneita', 'parantuneita', 'menehtyneitä', 'rokotettuja']
                i = 0
                while i < len(header):
                    file.write(header[i])
                    if i == len(header)-1:
                        file.write('\n')
                    else:
                        file.write(',')
                    i += 1
                self.header_saved = True
            infected = 0
            healed = 0
            dead = self.number_removed
            vaxxed = 0
            for body in self.people:
                if body.is_infected():
                    infected += 1
                if body.is_healed():
                    healed += 1
                if body.is_vaxxed():
                    vaxxed += 1
            simulation_round = self.simulation_round
            file.write(str(simulation_round) + ',' + str(infected) + ',' + str(healed) + ',' + str(dead) + ',' + str(vaxxed) + '\n')

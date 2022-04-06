import random
from coordinates import Coordinates


class Body:

    def __init__(self, seed):
        self.brain = None       # Brain-olio
        self.infected = False   # Is the person infected?
        self.contag = False     # Is the person contagious?
        self.vaxxed = False     # Is the person vaccinated?
        self.healed = False     # Onko henkilö sairastanut taudin ja parantunut siitä?
        self.sneezed = False
        self.disease_counter = 0   # Käytetään mittaamaan sairauden kestoa kierroksissa mitattuna
        self.world = None
        self.location = None    # Coordinates
        self.facing = None      # Direction-luokasta
        self.random = random.Random(seed)   # Asetetaan random seed

    def infect(self):
        # Parantuneet tai rokotetut eivät voi saada tautia
        if not self.vaxxed and not self.healed and not self.infected:
            self.infected = True

    def vaccinate(self):
        self.vaxxed = True

    def sneeze(self):
        # Aivastuksen todennäköisyys:
        sneeze_prob = 2     # %
        if self.random.random() <= sneeze_prob/100:   # if-lause suoritetaan sneeze_prob todennäköisyydellä
            self.sneezed = True

    def set_world(self, world, location, facing):
        """
        Asettaa hahmolle maailman.
        Metodia on tarkoitus käyttää World-luokan add_person-metodin kautta.
        """
        square = world.get_square(location)
        if not square.is_empty():
            return False
        else:
            self.world = world
            self.location = location
            self.facing = facing
            return True

    def set_brain(self, brain):
        """
        Lisää hahmolle "aivot" eli AI:n, joka kontrolloi hahmoa
        """
        self.brain = brain

    def move(self, distance, direction):
        """
        Liikuttaa hahmoa tiettyyn suuntaan, jos se on mahdollista. Palauttaa True, jos
        hahmo liikkuu onnistuneesti, ja False, jos se jää paikalleen.

        """
        new_coords = self.location.get_coords_in_direction(distance, direction)
        # Tarkistetaan, onko ruutu maailmassa:
        if self.world.contains_coordinates(new_coords):
            new_square = self.world.get_square(new_coords)
            # Tarkistetaan, onko se tyhjä:
            if new_square.is_empty():
                # Poistetaan hahmo vanhasta ruudusta
                old_square = self.world.get_square(self.location)
                old_square.remove_body()
                # Lisätään se uuteen ruutuun
                new_square.add_body(self)
                self.location = new_coords
                return True
        else:
            return False

    def check_contacts(self):
        # Tarkista onko hahmoja aivastustartuntaetäisyydellä:
        # Aivastustartuntaetäisyys on kaksi ruutua
        # Muista tarkistaa, että koordinaateilla olevat ruudut ovat maailmassa!
        # looppi koordinaattien muuttamiseksi ruuduiksi
        coordinates_list = self.location.get_adjacent(2)
        for location in coordinates_list:
            pass
            # self.world.contains()
            # Tarkista onko hahmoilla tauti+ovatko ne aivastaneet
            # Lisää todennäköisyyden tarkistaminen self.infectiin?
            # Joka loopissa ajetaan self.infect tietyllä todennäköisyydellä uudestaan, jolloin
            # todennäköisyys saada tauti kasvaa, kun lähellä on monta tartuttavaa hahmoa
        # Tämän jälkeen tarkista onko hahmoja tartuntaetäisyydellä (1 ruutu)

    def step(self):
        """
        Määrittää, mitä henkilö tekee jokaisella simulaation kierroksella ("step")

        Palauttaa False, jos henkilö on kuollut kierroksen aikana, ja True, jos se voi yrittää liikkua
        maailmassa.
        """
        # Aivastus on "voimassa" yhden kierroksen. Jos hahmo on aivastanut viime kierroksella,
        # aivastus "nollataan"
        if self.sneezed:
            self.sneezed = False
        # Aivastus jollakin todennäköisyydellä
        self.sneeze()
        # Tarkistetaan onko henkilö sairas ja tartuttava ja päivitetään disease counter
        if self.infected:
            if not self.contag:
                if self.disease_counter >= self.world.disease.incubation_period:
                    self.contag = True
                self.disease_counter += 1
            # Jos henkilö on tartuttava, tarkistetaan onko henkilö päässyt tartuttavan ajan yli
            elif self.contag:
                if self.disease_counter >= self.world.disease.incubation_period + self.world.disease.contag_period:
                    self.contag = False
                    self.infected = False
                    # Tarkistetaan, parantuuko vai menehtyykö sairastunut henkilö:
                    fatality_rate = self.world.disease.case_fatality_rate
                    if self.random.random() <= fatality_rate / 100:
                        # Poistetaan hahmo simulaatiosta
                        square = self.world.get_square(self.location)
                        square.remove_body()
                        self.world.remove_person(self)
                        return False
                    else:
                        self.healed = True
                        self.disease_counter = 0
                else:
                    self.disease_counter += 1

        # Määritetään erikseen metodi, joka määrittää saako hahmo taudin, jos se on terve
        # Tarkistetaan tässä, voiko hahmo saada taudin:
        # elif not self.healed and not self.vaxxed:
        # self.check_contacts()

        # Tämän jälkeen hahmo voi liikkua aivojen määräämän logiikan mukaan.
        self.brain.move_body()
        return True

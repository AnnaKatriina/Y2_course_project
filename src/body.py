import random

class Body:

    def __init__(self):
        self.brain = None
        self.infected = False   # Is the person infected?
        self.contag = False     # Is the person contagious?
        self.vaxxed = False
        self.healed = False     # Onko henkilö sairastanut taudin ja parantunut siitä?
        self.sneezed = False
        self.disease_counter = 0   # Käytetään mittaamaan sairauden kestoa kierroksissa mitattuna
        self.world = None
        self.location = None
        self.facing = None

    def infect(self):
        # Parantuneet tai rokotetut eivät voi saada tautia
        if not self.vaxxed and not self.healed and not self.infected:
            self.infected = True

    def vaccinate(self):
        self.vaxxed = True

    def sneeze(self):
        # Aivastuksen todennäköisyys:
        sneeze_prob = 2
        if random.random() < sneeze_prob/100:   # if-lause suoritetaan sneeze_prob todennäköisyydellä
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

    def check_contacts(self):
        pass
        # Tarkista onko hahmoja aivastustartuntaetäisyydellä:
        # Aivastustartuntaetäisyys on kaksi ruutua
            # Tarkista onko hahmoilla tauti+ovatko ne aivastaneet

    def step(self):
        """
        Määrittää, mitä henkilö tekee jokaisella simulaation kierroksella ("step")
        """
        # Aivastus on "voimassa" yhden kierroksen. Jos hahmo on aivastanut viime kierroksella,
        # Aivastus "nollataan"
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
                    self.healed = True  # Toistaiseksi kaikki taudin saaneet parantuvat, tämä muutetaan ohjelman myöhemmissä versioissa
                    self.disease_counter = 0
                else:
                    self.disease_counter += 1

        # Määritetään erikseen metodi, joka määrittää saako hahmo taudin, jos se on terve
        # elif not self.healed and not self.vaxxed:
        # self.check_contacts()

        # Näiden jälkeen hahmo liikkuu tai suorittaa logiikkansa mukaan tehtäviä, jotka määritellään brain-luokassa
        # self.brain.act()


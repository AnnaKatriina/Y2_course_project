class Body:

    def __init__(self):
        self.brain = None
        self.infected = False   # Is the person infected?
        self.contag = False     # Is the person contagious?
        self.vaxxed = False
        self.healed = False     # Onko henkilö sairastanut taudin ja parantunut siitä?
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

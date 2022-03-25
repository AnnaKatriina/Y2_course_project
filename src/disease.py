class Disease():

    def __init__(self, incubation_period, contag_period, infect_prob, death_prob):
        self.incubation_period = incubation_period  # Sairauden itämisaika, int
        self.contag_period = contag_period          # Tartuttavuusaika, int
        self.infect_prob = infect_prob              # Tartunnan todennäköisyys
        self.death_prob = death_prob                # Kuoleman todennäköisyys


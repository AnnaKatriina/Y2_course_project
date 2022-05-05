class Disease:

    def __init__(self, incubation_period, contag_period, infect_prob, case_fatality_rate):
        self.incubation_period = incubation_period      # Sairauden itämisaika, int
        self.contag_period = contag_period              # Tartuttavuusaika, int
        self.infect_prob = infect_prob                  # Tartunnan todennäköisyys, float
        self.case_fatality_rate = case_fatality_rate    # Kuoleman todennäköisyys, float
        # https://en.wikipedia.org/wiki/Case_fatality_rate

    def get_infect_prob(self):
        return self.infect_prob

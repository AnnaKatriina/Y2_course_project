from body import Body


class Brain(Body):
    """
    Luokka Brain kuvaa tekoälyä, joka ohjaa hahmon toimintaa.

    Brain-luokalla on useita alaluokkia, joilla on eri toimintalogiikat.

    Move-metodi täytyy määritellä erikseen jokaisessa alaluokassa.
    """

    def __init__(self, body):
        self.body = body

    def move_body(self):
        pass

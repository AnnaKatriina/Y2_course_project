class Square:

    """
    Simulaation maailma on jaettu ruutuihin.
    Jokaisessa ruudussa voi olla vain yksi hahmo, tai ruutu voi olla tyhjä.
    """

    def __init__(self):
        self.body = None    # None, jos ruutu on tyhjä

    def is_empty(self):
        """
        Palauttaa True, jos ruutu on tyhjä
        """
        return self.body is None

    def add_body(self, body):
        if self.is_empty():
            self.body = body

    def get_body(self):
        return self.body

    def remove_body(self):
        self.body = None

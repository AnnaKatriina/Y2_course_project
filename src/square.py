class Square:
    """
    Simulaation maailma on jaettu ruutuihin.
    Jokaisessa ruudussa voi olla vain yksi hahmo.
    """

    def __init__(self):
        self.body = None # None, jos ruutu on tyhjä

    def is_empty(self):
        # True, jos ruutu on tyhjä
        return self.body is None

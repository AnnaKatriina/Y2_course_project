import random
from brain import Brain
from direction import Direction


class Careless(Brain):
    """
    Careless-hahmo liikkuu tilassa satunnaisesti. Hahmo voi liikkua mihin tahansa suuntaan,
    välittämättä siitä mihin suuntaan se liikkui aikaisemmalla kierroksella.

    Hahmo liikkuu enintään yhden ruudun verran kierroksen aikana.

    Hahmo ei voi siirtyä samaan ruutuun toisen hahmon kanssa. Jos se yrittää siirtyä varattuun ruutuun,
    se jää paikalleen.
    """
    def __init__(self, body, seed):
        super().__init__(body)
        self.random = random.Random(seed)

    def move_body(self):
        direction_list = [Direction.NORTH, Direction.EAST, Direction.SOUTH, Direction.WEST]
        new_direction = self.random.choice(direction_list)
        self.body.move(1, new_direction)

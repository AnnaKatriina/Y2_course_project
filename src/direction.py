class Direction:

    NORTH = (0, -1)
    EAST = (1, 0)
    SOUTH = (0, 1)
    WEST = (-1, 0)

    @staticmethod
    def get_distance_step_x(direction):
        return direction[0]

    @staticmethod
    def get_distance_step_y(direction):
        return direction[1]

    @staticmethod
    def get_direction_list():
        return [Direction.NORTH, Direction.EAST, Direction.SOUTH, Direction.WEST]

    @staticmethod
    def get_next_clockwise(direction):
        """
        Palauttaa seuraavan suunnan 90 astetta myötäpäivään annetusta suunnasta.
        """
        direction_list = Direction.get_direction_list()
        index = direction_list.index(direction)
        return direction_list[(index + 1) % 4]

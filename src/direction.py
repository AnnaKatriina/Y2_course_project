class Direction:

    NORTH = (0, -1)
    EAST = (1, 0)
    SOUTH = (0, 1)
    WEST = (-1, 0)

    @staticmethod
    def get_distance_step_x(self, direction):
        return direction[0]

    @staticmethod
    def get_distance_step_y(self, direction):
        return direction[1]

    @staticmethod
    def get_direction_list(self):
        return [Direction.NORTH, Direction.EAST, Direction.SOUTH, Direction.WEST]

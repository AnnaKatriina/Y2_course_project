from brain import Brain
from direction import Direction


class Partier(Brain):
    """
    Juhlijahahmo etsii menoa ja meininkiä. Se siis yrittää siirtyä sinne, missä on mahdollisimman paljon muita hahmoja.

    """
    def __init__(self, body):
        super().__init__(body)

    def move_body(self):
        # Jos ei löydä muita hahmoja, liikkuu eteenpäin tai kääntyy, jos ei pysty liikkumaan
        next_direction = self.determine_direction()
        if next_direction:
            self.body.move(1, next_direction)
            self.body.set_facing(next_direction)

        else:
            turned = 0
            while turned < 360:
                facing = self.body.get_facing()
                if self.body.move(1, facing):
                    # hahmo onnistui siirtymään
                    break
                else:
                    # Käänny
                    new_facing = Direction.get_next_clockwise(facing)
                    self.body.set_facing(new_facing)
                    turned += 90

    def get_nearby_people(self, direction):
        """
        Etsii kaikki tietyssä suunnassa olevassa lohkossa olevat hahmot 3 ruudun etäisyydellä.
        """
        distance = 3
        coordinates_list = self.body.get_location().get_nearby_in_section(distance, direction)
        nearby_people = []
        for location in coordinates_list:
            if self.body.world.contains_coordinates(location):
                square = self.body.world.get_square(location)
                if not square.is_empty():
                    person = square.get_body()
                    nearby_people.append(person)
        return nearby_people

    def determine_direction(self):
        # best_distance = 1000
        best_people = 0
        new_direction = None
        current_location = self.body.get_location()
        for direction in Direction.get_direction_list():
            # Missä suunnassa on eniten ihmisiä?
            new_location = current_location.get_coords_in_direction(1, direction)
            # Jos ruutu ei ole tyhjä tai olemassa, ei tähän suuntaan kannata yrittää siirtyä
            if self.body.world.contains_coordinates(new_location):
                if self.body.world.get_square(new_location).is_empty():
                    # laske kuinka monta ihmistä on suunnassa olevassa lohkossa
                    people_list = self.get_nearby_people(direction)
                    if not people_list:
                        continue
                    number_people = len(people_list)
                    if number_people > best_people:
                        best_people = number_people
                        new_direction = direction

                    # laske summa etäisyyksistä kaikkiin lohkon hahmoihin
                    # distance_sum = 0
                    # for person in people_list:
                        # mitä enemmän hahmoja, sitä suurempi distance_sum
                        # others_location = person.get_location()
                        # distance_sum += new_location.get_distance_to(others_location)
                    # if distance_sum < best_distance:
                        # Jos etäisyys on pienempi kuin edellisessä parhaassa suunnassa, valitaan tämä suunta
                        # best_distance = distance_sum
                        # new_direction = direction
        return new_direction

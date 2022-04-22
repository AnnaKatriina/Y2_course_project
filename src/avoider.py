from brain import Brain
from direction import Direction


class Avoider(Brain):
    """
    Välttelijä yrittää pysyä aina vähintään 3 ruudun (aivastustartuntaetäisyys on 2 ruutua)
    päässä hahmosta, joka on tartuttava. Toteutetaan tämä algoritmilla, joka ensin tarkistaa,
    onko tietyllä etäisyydellä x- tai y- suunnassa tartuttavia hahmoja.

    Jos esimerkiksi x-suunnassa on tartuttava hahmo, välttelijä yrittää siirtyä x-suunnassa toiseen suuntaan.
    Jos tällä tavalla hahmo siirtyisi lähemmäs tai yhtä lähelle tartuttavaa hahmoa, se jää paikalleen.

    Toteutetaan tämä algoritmilla, joka ensin tarkistaa, onko tietyllä etäisyydellä x- tai y-suunnassa
    tartuttavia hahmoja. Jos esimerkiksi x-suunnassa on tartuttava hahmo, hahmotyyppi 1 yrittää siirtyä
    x-suunnassa toiseen suuntaan. Jos tällä tavalla hahmo siirtyisi lähemmäs tai yhtä lähelle tartuttavaa hahmoa,
    se jää paikalleen.

    Välttelijä näkee neljän ruudun päähän.

    """
    def __init__(self, body):
        super().__init__(body)

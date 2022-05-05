from PyQt5 import QtWidgets, QtCore, QtGui
from body_graphics_item import BodyGraphicsItem
from rectangle_graphics_item import RectangleGraphicsItem
from triangle_graphics_item import TriangleGraphicsItem
from cross_graphics_item import CrossGraphicsItem
from careless import Careless
from avoider import Avoider
from nurse import Nurse
from partier import Partier


class GUI(QtWidgets.QMainWindow):

    def __init__(self, world, square_size):
        super().__init__()
        self.setCentralWidget(QtWidgets.QWidget())

        self.vertical = QtWidgets.QVBoxLayout()     # Valikko
        self.horizontal = QtWidgets.QHBoxLayout()   # Valikko ja View vierekkäin (tämä on outer layout)

        # Vertical layout lisätään horizontal layoutin sisälle:
        self.horizontal.insertLayout(0, self.vertical)

        # Valikossa ylhäällä on FormLayout ja alhaalla vertical layout
        self.top_layout = QtWidgets.QFormLayout()
        self.buttons_layout = QtWidgets.QVBoxLayout()
        # Sisällytetään kenttä-layout ja painikkeet-layout valikko-layoutin sisälle:
        self.vertical.addLayout(self.top_layout)
        self.vertical.addLayout(self.buttons_layout)

        # Ikkunan main layout:
        self.centralWidget().setLayout(self.horizontal)

        self.world = world
        self.square_size = square_size
        self.added_people = []
        self.added_graphics_items = []

        self.scene = None
        self.view = None
        self.init_window()
        self.init_menu()

        self.add_world_grid_items()

        # Ajastin kutsuu update_all_people-metodia tietyn aikavälin välein
        self.timer = QtCore.QTimer()
        self.timer.timeout.connect(self.update_all_people)

    def start_timer(self):
        self.timer.start(1500)  # Millisekuntia
        self.start_button.setEnabled(False)
        self.stop_button.setEnabled(True)

    def stop_timer(self):
        self.timer.stop()
        self.start_button.setEnabled(True)
        self.stop_button.setEnabled(False)

    def init_window(self):
        # setGeometry(left, top, width, height)
        self.setGeometry(100, 80, 1150, 900)
        self.setWindowTitle("Tartuntatautisimulaatio")
        self.show()

        self.scene = QtWidgets.QGraphicsScene()
        self.scene.setSceneRect(0, 0, 1000, 800)

        self.view = QtWidgets.QGraphicsView(self.scene, self)
        self.view.adjustSize()
        self.view.show()
        self.horizontal.addWidget(self.view)

    def init_menu(self):

        """
        Lisää graafisen käyttöliittymän vasemmassa reunassa olevan valikon.

        Simulaation sairauden alustamiseen liittyvät kentät ja painikkeet:
        """

        self.info_button = QtWidgets.QPushButton("Ohjeet")
        # Lisää ohjeet-painikkeeseen kysymysmerkin kuva:
        info_icon = QtGui.QIcon(QtWidgets.QApplication.style().standardIcon
                                (QtWidgets.QStyle.SP_TitleBarContextHelpButton))
        self.info_button.setIcon(info_icon)
        self.info_button.clicked.connect(self.show_info_text)
        self.vertical.insertWidget(0, self.info_button)

        title1 = QtWidgets.QLabel("Tartuntataudin ominaisuudet")
        self.top_layout.addRow(title1)

        self.incubation = QtWidgets.QLineEdit()
        self.incubation.setValidator(QtGui.QIntValidator())
        self.incubation.validator().setRange(0, 2000)
        self.top_layout.addRow("Itämisaika (kierrosta)", self.incubation)

        self.contag = QtWidgets.QLineEdit()
        self.contag.setValidator(QtGui.QIntValidator())
        self.contag.validator().setRange(0, 2000)
        self.top_layout.addRow("Tartuttavuusaika (kierrosta)", self.contag)

        self.infect = QtWidgets.QLineEdit()
        self.infect.setValidator(QtGui.QDoubleValidator())
        self.infect.validator().setRange(0, 100)
        self.infect.validator().setDecimals(2)
        self.top_layout.addRow("Tartunnan todennäköisyys (%)", self.infect)

        self.fatality = QtWidgets.QLineEdit()
        self.fatality.setValidator(QtGui.QDoubleValidator())
        self.fatality.validator().setRange(0, 100)
        self.fatality.validator().setDecimals(2)
        self.top_layout.addRow("Kuolleisuus (%)", self.fatality)

        """
        Simulaation hahmojen alustamiseen liittyvät kentät:
        """
        self.init_people_menu()

        self.random_seed = QtWidgets.QLineEdit()
        self.random_seed.setValidator(QtGui.QIntValidator())
        self.random_seed.validator().setRange(0, 4000)
        self.top_layout.addRow("random seed", self.random_seed)

        """
        Värikoodien selitteet:
        """

        title4 = QtWidgets.QLabel("Värikoodit")
        self.top_layout.addRow(title4)
        self.init_color_info()

        """
        Simulaation aloitus- ja pysäytyspainikkeet:
        """

        self.in_button = QtWidgets.QPushButton("Alusta simulaatio")
        self.in_button.clicked.connect(self.init_simulation)
        self.buttons_layout.addWidget(self.in_button)

        self.start_button = QtWidgets.QPushButton("Start")
        self.start_button.clicked.connect(self.start_timer)
        self.start_button.setEnabled(False)
        self.buttons_layout.addWidget(self.start_button)

        self.stop_button = QtWidgets.QPushButton("Stop")
        self.stop_button.clicked.connect(self.stop_timer)
        self.stop_button.setEnabled(False)
        self.buttons_layout.addWidget(self.stop_button)

        self.restart_button = QtWidgets.QPushButton("Aloita alusta")
        self.restart_button.clicked.connect(self.start_again)
        self.buttons_layout.addWidget(self.restart_button)

    def init_people_menu(self):

        """
        Lisää valikkoon simulaation hahmojen alustamiseen liittyvät kentät.
        """

        title2 = QtWidgets.QLabel("Simulaation hahmotyypit")
        self.top_layout.addRow(title2)

        self.careless = QtWidgets.QLineEdit()
        self.careless.setValidator(QtGui.QIntValidator())
        self.careless.validator().setRange(0, 400)
        self.top_layout.addRow("Huoleton [ympyrä]", self.careless)

        self.nurse = QtWidgets.QLineEdit()
        self.nurse.setValidator(QtGui.QIntValidator())
        self.nurse.validator().setRange(0, 400)
        self.top_layout.addRow("Hoitaja [risti]", self.nurse)

        self.avoider = QtWidgets.QLineEdit()
        self.avoider.setValidator(QtGui.QIntValidator())
        self.avoider.validator().setRange(0, 400)
        self.top_layout.addRow("Välttelijä [neliö]", self.avoider)

        self.partier = QtWidgets.QLineEdit()
        self.partier.setValidator(QtGui.QIntValidator())
        self.partier.validator().setRange(0, 400)
        self.top_layout.addRow("Juhlija [kolmio]", self.partier)

        # Lisätään tyhjä rivi sairastuneiden määrän erottamiseksi hahmotyyppien alustuksesta:
        title3 = QtWidgets.QLabel(" ")
        self.top_layout.addRow(title3)

        self.number_infected = QtWidgets.QLineEdit()
        self.number_infected.setValidator(QtGui.QIntValidator())
        self.number_infected.validator().setRange(0, 400)
        self.top_layout.addRow("Sairastuneiden määrä", self.number_infected)

    def init_color_info(self):

        """
        Lisää valikkoon selitetekstit hahmojen värien merkityksestä.
        """

        # Lisätään buttons layoutin sisälle QGridLayout, johon lisätään kuvakkeet ja selitetekstit
        self.color_info_layout = QtWidgets.QGridLayout()
        self.buttons_layout.addLayout(self.color_info_layout)

        info_text = QtWidgets.QLabel("Sairastunut")
        info_icon = QtWidgets.QLabel()
        info_pic = QtGui.QPixmap("./pictures/darkred.png")
        info_icon.setPixmap(info_pic)

        info_text2 = QtWidgets.QLabel("Tartuttava")
        info_icon2 = QtWidgets.QLabel()
        info_pic2 = QtGui.QPixmap("./pictures/green.png")
        info_icon2.setPixmap(info_pic2)

        info_text3 = QtWidgets.QLabel("Altis")
        info_icon3 = QtWidgets.QLabel()
        info_pic3 = QtGui.QPixmap("./pictures/blue.png")
        info_icon3.setPixmap(info_pic3)

        info_text4 = QtWidgets.QLabel("Rokotettu")
        info_icon4 = QtWidgets.QLabel()
        info_pic4 = QtGui.QPixmap("./pictures/yellow.png")
        info_icon4.setPixmap(info_pic4)

        info_text5 = QtWidgets.QLabel("Parantunut")
        info_icon5 = QtWidgets.QLabel()
        info_pic5 = QtGui.QPixmap("./pictures/lightblue.png")
        info_icon5.setPixmap(info_pic5)

        # Siirrä rivit lähemmäs toisiaan:
        self.color_info_layout.setRowStretch(5, 3)
        self.color_info_layout.setColumnStretch(1, 3)

        # Lisää värikuvakkeet ja selitetekstit riveille ja sarakkeisiin
        # addWidget(row, column)
        self.color_info_layout.addWidget(info_icon, 0, 0)
        self.color_info_layout.addWidget(info_text, 0, 1)

        self.color_info_layout.addWidget(info_icon2, 1, 0)
        self.color_info_layout.addWidget(info_text2, 1, 1)

        self.color_info_layout.addWidget(info_icon3, 2, 0)
        self.color_info_layout.addWidget(info_text3, 2, 1)

        self.color_info_layout.addWidget(info_icon4, 3, 0)
        self.color_info_layout.addWidget(info_text4, 3, 1)

        self.color_info_layout.addWidget(info_icon5, 4, 0)
        self.color_info_layout.addWidget(info_text5, 4, 1)

    def init_simulation(self):
        # Tyhjennetään väliaikainen varastotiedosto ennen kuin uusi simulaatio aloitetaan
        with open('./saved_files/tartuntatautisimulaatio_stats_storage.csv', 'w') as file:
            file.truncate(0)
        # Jos kenttiä ei ole täytetty, käytetään oletusarvoja (kts. main.py)
        # Sairaus:
        inc_period = self.incubation.text()
        if inc_period:
            self.world.disease.incubation_period = int(inc_period)
        con_period = self.contag.text()
        if con_period:
            self.world.disease.contag_period = int(con_period)
        infect = self.infect.text()
        if infect:
            # Validatorin sallima desimaalierotin riippuu käyttöjärjestelmän kielestä.
            # Muutetaan pilkku pisteeksi, jotta python osaa muuttaa tekstin floatiksi.
            if "," in infect:
                dot_string = infect.replace(",", ".")
                self.world.disease.infect_prob = float(dot_string)
            else:
                self.world.disease.infect_prob = float(infect)
        fatality = self.fatality.text()
        if fatality:
            if "," in fatality:
                dot_string = fatality.replace(",", ".")
                self.world.disease.case_fatality_rate = float(dot_string)
            else:
                self.world.disease.case_fatality_rate = float(fatality)

        # Hahmot:
        # Jos käyttäjä jättää kentän tyhjäksi, ohjelma tulkitsee syötteen nollana.
        careless_number_text = self.careless.text()
        if careless_number_text:
            careless_number = int(careless_number_text)
        else:
            careless_number = 0

        nurse_number_text = self.nurse.text()
        if nurse_number_text:
            nurse_number = int(nurse_number_text)
        else:
            nurse_number = 0

        avoider_number_text = self.avoider.text()
        if avoider_number_text:
            avoider_number = int(avoider_number_text)
        else:
            avoider_number = 0

        partier_number_text = self.partier.text()
        if partier_number_text:
            partier_number = int(partier_number_text)
        else:
            partier_number = 0

        infected_number_text = self.number_infected.text()
        if infected_number_text:
            infected_number = int(infected_number_text)
        else:
            infected_number = 0

        random_seed_text = self.random_seed.text()
        if random_seed_text:
            random_seed = int(random_seed_text)
            self.world.set_random_seed(random_seed)

        # Tarkistetaan, ettei hahmoja ole liikaa:
        world_size = self.world.get_width() * self.world.get_height()
        if careless_number + nurse_number + avoider_number + partier_number > world_size:
            # Virheilmoitus:
            self.show_too_many_people()
        else:
            self.world.add_several_people(careless_number, nurse_number, avoider_number, partier_number)
            self.world.infect_several_people(infected_number)

            self.add_body_graphics_items()

            self.start_button.setEnabled(True)
            self.in_button.setEnabled(False)

    def add_world_grid_items(self):

        """
        Lisää ruudut maailmaan.
        """

        for i in range(self.world.get_width()):
            for j in range(self.world.get_height()):
                # Lisää ruutu
                x = i * self.square_size
                y = j * self.square_size
                square = QtWidgets.QGraphicsRectItem(x, y, self.square_size, self.square_size)
                color = QtGui.QColor(245, 245, 245)     # vaaleanharmaa
                brush = QtGui.QBrush(color)
                square.setBrush(brush)
                self.scene.addItem(square)

    def add_body_graphics_items(self):

        """
        Lisää kullekkin hahmolle oikean muotoisen graphics itemin.
        """

        for body in self.world.people:
            if body not in self.added_people:
                if isinstance(body.brain, Careless):
                    graphic_item = BodyGraphicsItem(body, square_size=self.square_size)
                elif isinstance(body.brain, Avoider):
                    graphic_item = RectangleGraphicsItem(body, square_size=self.square_size)
                elif isinstance(body.brain, Nurse):
                    graphic_item = CrossGraphicsItem(body, square_size=self.square_size)
                elif isinstance(body.brain, Partier):
                    graphic_item = TriangleGraphicsItem(body, square_size=self.square_size)
                else:
                    graphic_item = BodyGraphicsItem(body, square_size=self.square_size)
                self.scene.addItem(graphic_item)
                self.added_people.append(body)
                self.added_graphics_items.append(graphic_item)

    def remove_body_graphics_items(self):

        """
        Poistaa menehtyneiden hahmojen graphics itemit simulaatiosta.
        """

        # Haetaan tällä vuorolla poistetut hahmot:
        removed_people = self.world.get_removed_people()
        # Lista voi olla tyhjä:
        if removed_people:
            graphitems_to_remove = []
            for person in removed_people:
                for item in self.get_graphics_items():
                    if item.get_body() == person:
                        # Tämä item on poistettava
                        graphitems_to_remove.append(item)
            # Poistetaan itemit
            for item in graphitems_to_remove:
                self.scene.removeItem(item)
                self.added_graphics_items.remove(item)
            # Lopuksi tyhjennetään removed people
            self.world.reset_removed_people()

    def get_graphics_items(self):
        return self.added_graphics_items

    def update_all_people(self):

        """
        Päivittää simulaation graphics itemit vastaamaan hahmojen tilaa.
        Jos simulaatio ei jatku, pysäytä simulaatio ja anna mahdollisuus tallentaa tiedot tai aloittaa
        uusi simulaatio.
        """

        if self.world.one_round():
            # Poistetaan mahdollisten kuolleiden hahmojen graphics itemit:
            self.remove_body_graphics_items()
            for item in self.get_graphics_items():
                item.updateAll()
            # Tallennetaan tilanne:
            self.world.save_stats()
        else:
            # Päivitetään hahmojen värit ja paikat havainnollisuuden vuoksi
            self.remove_body_graphics_items()
            for item in self.get_graphics_items():
                item.updateAll()
            # Näytetään viestilaatikko simulaation päättymisestä
            self.show_end_dialog()

    def show_too_many_people(self):

        """
        Teksti, joka näytetään, jos käyttäjä yrittää lisätä simulaatioon enemmän hahmoja kuin maailmassa
        on ruutuja.
        """

        world_size = self.world.get_height()*self.world.get_width()
        self.err_too_many = QtWidgets.QLabel(f"Syötä yhteensä enintään {world_size} hahmoa")
        self.err_too_many.setStyleSheet('color: red')
        # Asettamalla indeksiksi 1 teksti lisätään Alusta simulaatio-napin yläpuolelle
        self.buttons_layout.insertWidget(1, self.err_too_many)
        # Viesti näkyy ruudulla lyhyen aikaa:
        QtCore.QTimer.singleShot(4000, self.err_too_many.deleteLater)

    def show_end_dialog(self):

        """
        Näyttää käyttäjälle ilmoituslaatikon, kun simulaatio on päättynyt.

        Simulaatio päättyy, jos jäljellä ei ole yhtään tartuttavaa hahmoa tai simulaatiossa ei ole jäljellä hahmoja,
        jotka voisivat saada taudin.
        """

        self.stop_timer()

        # Muutetaan hahmojen värit haaleammiksi indikoimaan simulaation päättymistä
        for item in self.get_graphics_items():
            item.setOpacity(0.5)

        msg = QtWidgets.QMessageBox()
        msg.setIcon(QtWidgets.QMessageBox.Information)

        msg.setText("Simulaatio on päättynyt.")
        msg.setInformativeText("Jäljellä ei ole yhtään tartuttavaa henkilöä tai kaikki simulaation henkilöt "
                               "ovat saaneet taudin tai rokotuksen.")
        msg.setWindowTitle("Tartuntatautisimulaatio")
        new_round = msg.addButton("Aloita uusi", QtWidgets.QMessageBox.AcceptRole)
        save = msg.addButton("Tallenna tiedot", QtWidgets.QMessageBox.ActionRole)
        close = msg.addButton("Sulje", QtWidgets.QMessageBox.RejectRole)

        msg.exec_()
        if msg.clickedButton() == new_round:
            self.start_again()
        if msg.clickedButton() == close:
            # Jotta simulaatiota ei voisi "ajaa" muutoin kuin valitsemalla Aloita alusta:
            self.start_button.setEnabled(False)
            self.stop_button.setEnabled(False)
        if msg.clickedButton() == save:
            self.save_stats_to_file()
            self.start_button.setEnabled(False)
            self.stop_button.setEnabled(False)

    def save_stats_to_file(self):
        """
        Avaa tiedostonhallinta, jotta käyttäjä voi tallentaa simulaation tiedot.
        """
        file_filter = 'Data File (*.csv))'
        filename = QtWidgets.QFileDialog.getSaveFileName(self, 'Tallenna simulaation tiedot', filter=file_filter)
        if not filename[0] == '':
            with open(filename[0], 'w') as new_file, \
                    open('./saved_files/tartuntatautisimulaatio_stats_storage.csv', 'r') as storage_file:
                for line in storage_file:
                    new_file.write(line)

    def show_info_text(self):
        """
        Käyttäjän painaessa Ohjeet-nappia näyttää ikkunan, joka sisältää ohjeita ohjelman käyttämiseen.
        """
        self.stop_timer()
        with open("./text/info_text.txt", "rb") as f:
            msg = f.read()
        msg_text = msg.decode("utf-8")
        QtWidgets.QMessageBox.about(self, "Ohjeet", msg_text)

    def start_again(self):
        """
        Alustaa simulaation tyhjäksi uutta simulaatiota varten.
        """
        self.stop_timer()
        # Poistetaan body graphichs itemit scenestä
        for item in self.get_graphics_items():
            self.scene.removeItem(item)
        # Tyhjennä listat
        self.added_people = []
        self.added_graphics_items = []
        # Poista hahmot myös maailmasta
        self.world.reset_people()
        self.world.reset_removed_people()
        # Alustetaan ruudut uudestaan tyhjiksi
        self.world.reset_squares()

        # Tyhjennä tiedosto, johon tallennetaan simulaation tietoja:
        with open('./saved_files/tartuntatautisimulaatio_stats_storage.csv', 'w') as file:
            file.truncate(0)

        self.in_button.setEnabled(True)
        self.start_button.setEnabled(False)
        self.stop_button.setEnabled(False)

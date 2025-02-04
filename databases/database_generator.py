import sqlite3
import sys
import os
from pathlib import Path

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils import generate_api_key, hash_plain_text


class WP2DatabaseGenerator:
    def __init__(self, database_file, overwrite=False, initial_data=False):
        self.database_file = Path(database_file)
        self.create_initial_data = initial_data
        self.database_overwrite = overwrite
        self.test_file_location()
        self.conn = sqlite3.connect(self.database_file)

    def generate_database(self):
        self.create_table_beperkingen()
        self.create_table_beperkingcategorieën()
        self.create_table_beschikbaarheid()
        self.create_table_contact_voorkeuren()
        self.create_table_hulpmiddelen()
        self.create_table_onderzoek_typen()
        self.create_table_onderzoek_voorkeuren()
        self.create_table_statussen()
        self.create_table_organisaties()
        self.create_table_onderzoeken()
        self.create_table_gebruikers()
        self.create_table_gebruiker_onderzoek()
        self.create_table_gebruiker_beperking()
        self.create_table_gebruiker_contact_voorkeur()
        self.create_table_gebruiker_onderzoek_voorkeur()
        self.create_table_gebruiker_hulpmiddelen()
        self.create_table_gebruiker_beschikbaarheid()
        if self.create_initial_data:
            self.insert_beperkingen()
            self.insert_beperkingcategorieën()
            self.insert_beschikbaarheid()
            self.insert_contact_voorkeuren()
            self.insert_hulpmiddelen()
            self.insert_onderzoek_typen()
            self.insert_onderzoek_voorkeuren()
            self.insert_statussen()
            self.insert_organisaties()
            self.insert_onderzoeken()
            self.insert_gebruikers()
            
    def create_table_statussen(self):
        create_statement = """
        CREATE TABLE IF NOT EXISTS statussen (
            status_id INTEGER PRIMARY KEY AUTOINCREMENT,
            status TEXT NOT NULL           
            );
        """
        self.__execute_transaction_statement(create_statement)
        print("✅ Statussentabel aangemaakt")
        
    def create_table_gebruikers(self):
        create_statement = """
        CREATE TABLE IF NOT EXISTS gebruikers (
            gebruiker_id INTEGER PRIMARY KEY AUTOINCREMENT,
            voornaam TEXT,
            tussenvoegsel TEXT,
            achternaam TEXT,
            postcode TEXT,
            geslacht TEXT,
            email TEXT NOT NULL,
            telefoonnummer TEXT,
            geboortedatum TEXT,
            introductie TEXT,
            bijzonderheden TEXT,
            voorwaarden_akkoord INTEGER DEFAULT 0,
            toezichthouder INTEGER DEFAULT 0,
            naam_voogd TEXT,
            email_voogd TEXT,
            telefoonnummer_voogd TEXT,
            wachtwoord BLOB NOT NULL,
            status_id INTEGER DEFAULT 1,
            beheerder INTEGER DEFAULT 0,
            FOREIGN KEY (beperking_id) REFERENCES beperkingen(beperking_id),
            FOREIGN KEY (onderzoek_type_id) REFERENCES onderzoek_typen(onderzoek_type_id),
            FOREIGN KEY (status_id) REFERENCES statussen(status_id)
            );
        """
        self.__execute_transaction_statement(create_statement)
        print("✅ Gebruikerstabel aangemaakt")

    def create_table_organisaties(self):
        create_statement = """
        CREATE TABLE IF NOT EXISTS organisaties (
            organisatie_id INTEGER PRIMARY KEY AUTOINCREMENT,
            naam TEXT,
            organisatie_type TEXT,
            website TEXT,
            beschrijving TEXT,
            contactpersoon TEXT,
            email TEXT NOT NULL,
            telefoonnummer TEXT,
            overige_details TEXT,
            status_id INTEGER DEFAULT 1,
            wachtwoord BLOB NOT NULL,
            api_key TEXT NOT NULL,
            FOREIGN KEY (status_id) REFERENCES statussen(status_id)                
            );
        """
        self.__execute_transaction_statement(create_statement)
        print("✅ Organisatiestabel aangemaakt")
        
    def create_table_onderzoek_typen(self):
        create_statement = """
        CREATE TABLE IF NOT EXISTS onderzoek_typen (
            onderzoek_type_id INTEGER PRIMARY KEY AUTOINCREMENT,
            onderzoek_type TEXT NOT NULL           
            );
        """
        self.__execute_transaction_statement(create_statement)
        print("✅ Onderzoek_typentabel aangemaakt")
        
    def create_table_onderzoeken(self):
        create_statement = """
        CREATE TABLE IF NOT EXISTS onderzoeken (
            onderzoek_id INTEGER PRIMARY KEY AUTOINCREMENT,
            titel TEXT NOT NULL,
            status_id INTEGER DEFAULT 1,
            beschikbaar INTEGER DEFAULT 0,
            beschrijving TEXT,
            begindatum TEXT,
            einddatum TEXT,
            onderzoek_type_id INTEGER,
            locatie TEXT,
            met_beloning INTEGER,
            beloning TEXT,
            leeftijd_doelgroep_van INTEGER,
            leeftijd_doelgroep_tot INTEGER,
            beperking_categorie_id INTEGER,
            organisatie_id INTEGER NOT NULL,
            FOREIGN KEY (status_id) REFERENCES statussen(status_id),           
            FOREIGN KEY (onderzoek_type_id) REFERENCES onderzoek_typen(onderzoek_type_id),
            FOREIGN KEY (beperking_categorie_id) REFERENCES beperking_categorieën(beperking_categorie_id),
            FOREIGN KEY (organisatie_id) REFERENCES organisaties(organisatie_id)
            );
        """
        self.__execute_transaction_statement(create_statement)
        print("✅ Onderzoekentabel aangemaakt")
    
    def create_table_beperkingen(self):
        create_statement = """
        CREATE TABLE IF NOT EXISTS beperkingen (
            beperking_id INTEGER PRIMARY KEY AUTOINCREMENT,
            beperking_naam TEXT NOT NULL,
            beperking_categorie_id INTEGER NOT NULL,
            FOREIGN KEY (beperking_categorie_id) REFERENCES beperkingcategorieën(beperking_categorie_id)            
            );
        """
        self.__execute_transaction_statement(create_statement)
        print("✅ Beperkingentabel aangemaakt")
        
    def create_table_beperkingcategorieën(self):
        create_statement = """
        CREATE TABLE IF NOT EXISTS beperkingcategorieën (
            beperking_categorie_id INTEGER PRIMARY KEY AUTOINCREMENT,
            beperking_categorie TEXT NOT NULL           
            );
        """
        self.__execute_transaction_statement(create_statement)
        print("✅ Beperkingcategorieëntabel aangemaakt")
        
    def create_table_gebruiker_onderzoek(self):
        create_statement = """
        CREATE TABLE IF NOT EXISTS gebruiker_onderzoek (
            gebruiker_id INTEGER,
            onderzoek_id INTEGER,
            status_id INTEGER DEFAULT 1,
            FOREIGN KEY (gebruiker_id) REFERENCES gebruikers(gebruiker_id),
            FOREIGN KEY (onderzoek_id) REFERENCES onderzoeken(onderzoek_id),           
            FOREIGN KEY (status_id) REFERENCES statussen(status_id)            
            );
        """
        self.__execute_transaction_statement(create_statement)
        print("✅ Gebruiker/Onderzoektabel aangemaakt")
        
    def create_table_gebruiker_beperking(self):
        create_statement = """
        CREATE TABLE IF NOT EXISTS gebruiker_beperking (
            gebruiker_id INTEGER,
            beperking_id INTEGER,
            FOREIGN KEY (gebruiker_id) REFERENCES gebruikers(gebruiker_id),
            FOREIGN KEY (beperking_id) REFERENCES beperkingen(beperking_id)   
            );
        """
        self.__execute_transaction_statement(create_statement)
        print("✅ Gebruiker/Beperkingtabel aangemaakt")
        
    def create_table_contact_voorkeuren(self):
        create_statement = """
        CREATE TABLE IF NOT EXISTS gebruiker_contact_voorkeur (
            contact_voorkeur_id INTEGER,
            contact_voorkeur_naam TEXT NOT NULL          
            );
        """
        self.__execute_transaction_statement(create_statement)
        print("✅ Contactvoorkeurentabel aangemaakt")
        
    def create_table_gebruiker_contact_voorkeur(self):
        create_statement = """
        CREATE TABLE IF NOT EXISTS gebruiker_contact_voorkeur (
            gebruiker_id INTEGER,
            onderzoek_id INTEGER,
            status_id INTEGER DEFAULT 1,
            FOREIGN KEY (gebruiker_id) REFERENCES gebruikers(gebruiker_id),
            FOREIGN KEY (onderzoek_id) REFERENCES onderzoeken(onderzoek_id)            
            FOREIGN KEY (status_id) REFERENCES statussen(status_id)            
            );
        """
        self.__execute_transaction_statement(create_statement)
        print("✅ Gebruiker/Contactvoorkeurentabel aangemaakt")
        
    def create_table_onderzoek_voorkeuren(self):
        create_statement = """
        CREATE TABLE IF NOT EXISTS gebruiker_contact_voorkeur (
            onderzoek_voorkeur_id INTEGER,
            onderzoek_voorkeur_naam TEXT NOT NULL          
            );
        """
        self.__execute_transaction_statement(create_statement)
        print("✅ Onderzoeksvoorkeurentabel aangemaakt")
        
    def create_table_gebruiker_onderzoek_voorkeur(self):
        create_statement = """
        CREATE TABLE IF NOT EXISTS gebruiker_onderzoek (
            gebruiker_id INTEGER,
            onderzoek_id INTEGER,
            status_id INTEGER DEFAULT 1,
            FOREIGN KEY (gebruiker_id) REFERENCES gebruikers(gebruiker_id),
            FOREIGN KEY (onderzoek_id) REFERENCES onderzoeken(onderzoek_id)            
            FOREIGN KEY (status_id) REFERENCES statussen(status_id)            
            );
        """
        self.__execute_transaction_statement(create_statement)
        print("✅ Gebruiker/Onderzoeksvoorkeurentabel aangemaakt")
      
    def create_table_hulpmiddelen(self):
        create_statement = """
        CREATE TABLE IF NOT EXISTS hulpmiddelen (
            hulpmiddel_id INTEGER,
            hulpmiddel_naam TEXT NOT NULL          
            );
        """
        self.__execute_transaction_statement(create_statement)
        print("✅ Hulpmiddelentabel aangemaakt")
          
    def create_table_gebruiker_hulpmiddelen(self):
        create_statement = """
        CREATE TABLE IF NOT EXISTS gebruiker_hulpmiddelen (
            gebruiker_id INTEGER,
            onderzoek_id INTEGER,
            status_id INTEGER DEFAULT 1,
            FOREIGN KEY (gebruiker_id) REFERENCES gebruikers(gebruiker_id),
            FOREIGN KEY (onderzoek_id) REFERENCES onderzoeken(onderzoek_id)            
            FOREIGN KEY (status_id) REFERENCES statussen(status_id)            
            );
        """
        self.__execute_transaction_statement(create_statement)
        print("✅ Gebruiker/Hulpmiddelentabel aangemaakt")
      
    def create_table_beschikbaarheid(self):
        create_statement = """
        CREATE TABLE IF NOT EXISTS beschikbaarheid_voorkeuren (
            beschikbaarheid_voorkeur_id INTEGER,
            beschikbaarheid_voorkeur_naam TEXT NOT NULL          
            );
        """
        self.__execute_transaction_statement(create_statement)
        print("✅ Beschikbaarheidtabel aangemaakt")
          
    def create_table_gebruiker_beschikbaarheid(self):
        create_statement = """
        CREATE TABLE IF NOT EXISTS gebruiker_beschikbaarheid (
            gebruiker_id INTEGER,
            onderzoek_id INTEGER,
            status_id INTEGER DEFAULT 1,
            FOREIGN KEY (gebruiker_id) REFERENCES gebruikers(gebruiker_id),
            FOREIGN KEY (onderzoek_id) REFERENCES onderzoeken(onderzoek_id)            
            FOREIGN KEY (status_id) REFERENCES statussen(status_id)            
            );
        """
        self.__execute_transaction_statement(create_statement)
        print("✅ Gebruiker/Beschikbaarheidtabel aangemaakt")    
        
    def insert_gebruikers(self):
        gebruikers = [
            ['Veron', '', 'Wormeester', '2573BM', 'M', 'veron@gmail.com', '0612345678', '1985-01-01', 0, 'Geen', 'Veron Wormeester is een beheerder', 'Geen bijzonderheden', 1, 0, '', '', '', 'Email', 0, 'Doordeweeks', 1, 2, 'veron'],
            ['Karlijn', '', 'Hermens', '5678CD', 'F', 'karlijn@gmail.com', '0612345680', '1985-05-05', 2, 'Rolstoel', 'Karlijn Hermens is een ervaringsdeskundige', 'Geen bijzonderheden', 1, 0, '', '', '', 'Telefonisch', 3, 'Weekend', 0, 1, 'karlijn'],
            ['Alice', 'de', 'Vries', '9101EF', 'F', 'alice@gmail.com', '0612345682', '1995-10-10', 3, 'Geen', 'Alice de Vries is een ervaringsdeskundige', 'Geen bijzonderheden', 1, 1, 'Bob de Vries', 'bob@gmail.com', '0612345683', 'Email', 1, 'Doordeweeks', 0, 2, 'alice'],
            ['Bob', '', 'Jansen', '1121GH', 'M', 'bob@gmail.com', '0612345684', '1980-12-12', 0, 'Geen', 'Bob Jansen is een ervaringsdeskundige (die functioneert als begeleider voor iemand met een beperking)', 'Geen bijzonderheden', 1, 0, '', '', '', 'Email', 3, 'Weekend', 0, 2, 'bob']
        ]
        for i in range(len(gebruikers)):
            gebruikers[i][-1] = hash_plain_text(gebruikers[i][-1])
            
        insert_statement = """
        INSERT INTO gebruikers (
            voornaam, tussenvoegsel, achternaam, postcode, geslacht, email, telefoonnummer, geboortedatum, beperking_id, hulpmiddelen, introductie, bijzonderheden, voorwaarden_akkoord, toezichthouder, naam_voogd, email_voogd, telefoonnummer_voogd, contact_voorkeur, onderzoek_type_id, beschikbaarheid, beheerder, status_id, wachtwoord
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?);
        """
        self.__execute_many_transaction_statement(insert_statement, gebruikers)
        print("✅ Dummygebruikers aangemaakt")

    def insert_organisaties(self):
        organisaties = [
            [
                'ZorgVitaal', 'Zorginstelling', 'www.zorginstelling.nl', 'Een toonaangevende zorginstelling in Nederland.',
                'Jan Jansen', 'info@zorginstelling.nl', '020-1234567', 'Gespecialiseerd in ouderenzorg en thuiszorg.', 2, 'zorg123'
            ],
            [
                'DataFocus', 'Onderzoeksbureau', 'www.onderzoeksbureau.nl', 'Gespecialiseerd in marktonderzoek en data-analyse.',
                'Marie de Vries', 'contact@onderzoeksbureau.nl', '030-9876543', 'Wij werken voor grote bedrijven en overheden.', 3, 'onderzoek123'
            ],
            [
                'Tech Solutions', 'Technologiebedrijf', 'www.techbedrijf.nl', 'Innovatieve oplossingen voor de toekomst.',
                'Ali Khan', 'sales@techbedrijf.nl', '088-1234567', 'Wij ontwikkelen software en hardware voor diverse industrieën.', 2, 'tech123'
            ],
            [
                'NVC', 'Openbaar Vervoer Bedrijf', 'www.ovbedrijf.nl', 'Verantwoordelijk voor het openbaar vervoer in Nederland.',
                'Sara de Boer', 'info@ovbedrijf.nl', '0900-9292', 'Wij streven naar toegankelijk OV voor iedereen.', 2, 'ov123'
            ],
            [
                'CultuurBrug', 'Museumorganisatie', 'www.museumnederland.nl', 'Een organisatie die musea ondersteunt bij toegankelijkheid.',
                'Peter van der Meer', 'info@museumnederland.nl', '070-1234567', 'Wij helpen musea toegankelijker te worden.', 2, 'museum123'
            ]
        ]
        for i in range(len(organisaties)):
            organisaties[i][-1] = hash_plain_text(organisaties[i][-1])
            api_key = generate_api_key()
            organisaties[i].append(api_key)
            
        insert_statement = """
        INSERT INTO organisaties (
            naam, organisatie_type, website, beschrijving, contactpersoon, email, telefoonnummer, overige_details, status_id, wachtwoord, api_key
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?);
        """
        self.__execute_many_transaction_statement(insert_statement, organisaties)
        print("✅ Dummyorganisaties aangemaakt")

    def insert_onderzoek_typen(self):
        onderzoek_typen = [
            ("Fysiek",),
            ("Online",),
            ("Telefonisch",)
        ]
        insert_statement = "INSERT INTO onderzoek_typen (onderzoek_type) VALUES (?);"
        self.__execute_many_transaction_statement(insert_statement, onderzoek_typen)
        print("✅ Onderzoek_typen aangemaakt")
        
    def insert_onderzoeken(self):
        onderzoeken = [
            (
                'Toegankelijkheid van openbare gebouwen',
                'Een onderzoek naar de toegankelijkheid van openbare gebouwen voor mensen met een fysieke beperking.',
                '2023-03-01', '2023-09-01', 3, 'Amsterdam', 1, '50 euro cadeaubon', 18, 65, 3, 1
            ),
            (
                'Gebruiksvriendelijkheid van websites voor slechtzienden',
                'Onderzoek naar hoe websites beter toegankelijk gemaakt kunnen worden voor mensen met een visuele beperking.',
                '2023-04-15', '2023-10-15', 2, 'Online', 1, '75 euro cadeaubon', 18, 55, 2, 3
            ),
            (
                'Toegankelijkheid van het OV voor rolstoelgebruikers',
                'Een studie naar de ervaringen van rolstoelgebruikers met het openbaar vervoer in Nederland.',
                '2023-05-01', '2023-11-01', 3, 'Rotterdam', 0, 'Geen', 18, 80, 3, 4
            ),
            (
                'Effectiviteit van toegankelijke apps',
                'Onderzoek naar hoe apps beter ontworpen kunnen worden voor mensen met een cognitieve beperking.',
                '2023-06-01', '2023-12-01', 1, 'Telefoon', 1, 'toegankelijkheidspakket twv 100 euro', 45, 65, 4, 3
            ),
            (
                'Toegankelijkheid van musea voor doven en slechthorenden',
                'Een onderzoek naar hoe musea hun tentoonstellingen toegankelijker kunnen maken voor doven en slechthorenden.',
                '2023-07-01', '2024-01-01', 3, 'Groningen', 0, 'Geen', 18, 75, 1, 5
            )
        ]
        insert_statement = """
        INSERT INTO onderzoeken (
            titel, beschrijving, begindatum, einddatum, onderzoek_type_id, locatie, met_beloning, beloning, leeftijd_doelgroep_van, leeftijd_doelgroep_tot, beperking_categorie_id, organisatie_id
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?);
        """
        self.__execute_many_transaction_statement(insert_statement, onderzoeken)
        print("✅ Dummyonderzoeken aangemaakt")
        
    def insert_beperkingen(self):
        beperkingen = [
            ("Doof", 1),
            ("Slechthorend", 1),
            ("Doofblind", 1),
            ("Blind", 2),
            ("Slechtziend", 2),
            ("Kleurenblind", 2),
            ("Doofblind", 2),
            ("Amputatie en mismaaktheid", 3),
            ("Artritus", 3),
            ("Fibromyalgie", 3),
            ("Reuma", 3),
            ("Verminderde handvaardigheid", 3),
            ("Spierdystrofie", 3),
            ("RSI", 3),
            ("Tremor en Spasmen", 3),
            ("Quadriplegie of tetraplegie", 3),
            ("ADHD", 4),
            ("Autisme", 4),
            ("Dyslexie", 4),
            ("Dyscalculie", 4),
            ("Leerstoornis", 4),
            ("Geheugen beperking", 4),
            ("Multiple Sclerose", 4),
            ("Epilepsie", 4),
            ("Migraine", 4)
        ]
        insert_statement = "INSERT INTO beperkingen (beperking_naam, beperking_categorie_id) VALUES (?, ?);"
        self.__execute_many_transaction_statement(insert_statement, beperkingen)
        print("✅ Beperkingen aangemaakt")
        
    def insert_beperkingcategorieën(self):
        beperkingcategorieën = [
            ("Auditieve beperkingen",),
            ("Visuele beperkingen",),
            ("Motorische / lichamelijke beperkingen",),
            ("Cognitieve / neurologische beperkingen",)
        ]
        insert_statement = "INSERT INTO beperkingcategorieën (beperking_categorie) VALUES (?);"
        self.__execute_many_transaction_statement(insert_statement, beperkingcategorieën)
        print("✅ Beperkingcategorieën aangemaakt")
        
    def insert_statussen(self):
        statussen = [
            ("Nieuw",),
            ("Goedgekeurd",),
            ("Afgekeurd",),
            ("Gesloten",)
        ]
        insert_statement = "INSERT INTO statussen (status) VALUES (?);"
        self.__execute_many_transaction_statement(insert_statement, statussen)
        print("✅ Statussen aangemaakt")

    def __execute_many_transaction_statement(self, create_statement, list_of_parameters=()):
        c = self.conn.cursor()
        c.executemany(create_statement, list_of_parameters)
        self.conn.commit()

    def __execute_transaction_statement(self, create_statement, parameters=()):
        c = self.conn.cursor()
        c.execute(create_statement, parameters)
        self.conn.commit()

    def test_file_location(self):
        if self.database_file.exists():
            if not self.database_overwrite:
                raise ValueError(
                    f"Database file {self.database_file} already exists, set overwrite=True to overwrite"
                )
            else:
                self.database_file.unlink()
                print("✅ Database already exists, deleted")

        if not self.database_file.exists():
            try:
                self.database_file.touch()
                print("✅ New database setup")
            except Exception as e:
                raise ValueError(
                    f"Could not create database file {self.database_file} due to error {e}"
                )

if __name__ == "__main__":
    script_directory = Path(__file__).parent.resolve()
    database_path = script_directory / "database.db"

    database_generator = WP2DatabaseGenerator(
        database_path, overwrite=True, initial_data=True
    )
    database_generator.generate_database()
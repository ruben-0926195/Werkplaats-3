import sqlite3
import sys
import os
from pathlib import Path

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils import hash_plain_text


class WP2DatabaseGenerator:
    def __init__(self, database_file, overwrite=False, initial_data=False):
        self.database_file = Path(database_file)
        self.create_initial_data = initial_data
        self.database_overwrite = overwrite
        self.test_file_location()
        self.conn = sqlite3.connect(self.database_file)

    def generate_database(self):
        self.create_table_beperkingen()
        self.create_table_organisaties()
        self.create_table_onderzoeken()
        self.create_table_gebruikers()
        self.create_table_gebruiker_onderzoek()
        self.create_table_gebruiker_beperking()
        self.create_table_jwt_blacklist()
        if self.create_initial_data:
            self.insert_beperkingen()
            self.insert_organisaties()
            self.insert_onderzoeken()
            self.insert_gebruikers()
            self.insert_gebruiker_onderzoek()
            self.insert_gebruiker_beperking()
     
    def create_table_beperkingen(self):
        create_statement = """
        CREATE TABLE IF NOT EXISTS beperkingen (
            beperking_id INTEGER PRIMARY KEY AUTOINCREMENT,
            beperking_naam TEXT NOT NULL,
            beperking_categorie TEXT NOT NULL            
            );
        """
        self.__execute_transaction_statement(create_statement)
        print("✅ Beperkingentabel aangemaakt")
           
    def create_table_organisaties(self):
        create_statement = """
        CREATE TABLE IF NOT EXISTS organisaties (
            organisatie_id INTEGER PRIMARY KEY AUTOINCREMENT,
            organisatie_naam TEXT,
            organisatie_type TEXT,
            website TEXT,
            beschrijving TEXT,
            contactpersoon TEXT,
            email TEXT NOT NULL,
            wachtwoord BLOB NOT NULL,
            telefoonnummer TEXT,
            overige_details TEXT,
            status TEXT         
            );
        """
        self.__execute_transaction_statement(create_statement)
        print("✅ Organisatiestabel aangemaakt")
        
    def create_table_onderzoeken(self):
        create_statement = """
        CREATE TABLE IF NOT EXISTS onderzoeken (
            onderzoek_id INTEGER PRIMARY KEY AUTOINCREMENT,
            titel TEXT NOT NULL,
            status TEXT,
            beschikbaar INTEGER DEFAULT 0,
            beschrijving TEXT,
            begindatum TEXT,
            einddatum TEXT,
            onderzoek_type TEXT,
            locatie TEXT,
            met_beloning INTEGER,
            beloning TEXT,
            leeftijd_doelgroep_van INTEGER,
            leeftijd_doelgroep_tot INTEGER,
            beperking TEXT,
            organisatie_id INTEGER NOT NULL,
            FOREIGN KEY (organisatie_id) REFERENCES organisaties(organisatie_id)
            );
        """
        self.__execute_transaction_statement(create_statement)
        print("✅ Onderzoekentabel aangemaakt")
        
    def create_table_gebruikers(self):
        create_statement = """
        CREATE TABLE IF NOT EXISTS gebruikers (
            gebruiker_id INTEGER PRIMARY KEY AUTOINCREMENT,
            voornaam TEXT,
            tussenvoegsel TEXT,
            achternaam TEXT,
            geboortedatum TEXT,
            geslacht TEXT,
            postcode TEXT,
            telefoonnummer TEXT,
            email TEXT NOT NULL,
            wachtwoord BLOB NOT NULL,
            hulpmiddelen TEXT,
            contact_voorkeur TEXT,
            introductie TEXT,
            onderzoektype_voorkeur TEXT,
            bijzonderheden_beperkingen TEXT,
            bijzonderheden_beschikbaarheid TEXT,
            status TEXT,
            beheerder INTEGER DEFAULT 0,
            voorwaarden_akkoord INTEGER DEFAULT 0,
            heeft_voogd INTEGER DEFAULT 0,
            naam_voogd TEXT,
            email_voogd TEXT,
            telefoonnummer_voogd TEXT
            );
        """
        self.__execute_transaction_statement(create_statement)
        print("✅ Gebruikerstabel aangemaakt")
    
    def create_table_gebruiker_onderzoek(self):
        create_statement = """
        CREATE TABLE IF NOT EXISTS gebruiker_onderzoek (
            onderzoek_id INTEGER,
            gebruiker_id INTEGER,
            status TEXT,
            FOREIGN KEY (onderzoek_id) REFERENCES onderzoeken(onderzoek_id),         
            FOREIGN KEY (gebruiker_id) REFERENCES gebruikers(gebruiker_id)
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
        
    def create_table_jwt_blacklist(self):
        create_statement = """
        CREATE TABLE IF NOT EXISTS jwt_blacklist (
            jwt_id TEXT PRIMARY KEY        
            );
        """
        self.__execute_transaction_statement(create_statement)
        print("✅ jwt_blacklisttabel aangemaakt")
        
    def insert_beperkingen(self):
        beperkingen = [
            ("Doof", "Auditieve beperkingen"),
            ("Slechthorend", "Auditieve beperkingen"),
            ("Doofblind", "Auditieve beperkingen"),
            ("Blind", "Visuele beperkingen"),
            ("Slechtziend", "Visuele beperkingen"),
            ("Kleurenblind", "Visuele beperkingen"),
            ("Doofblind", "Visuele beperkingen"),
            ("Amputatie en mismaaktheid", "Motorische / lichamelijke beperkingen"),
            ("Artritus", "Motorische / lichamelijke beperkingen"),
            ("Fibromyalgie", "Motorische / lichamelijke beperkingen"),
            ("Reuma", "Motorische / lichamelijke beperkingen"),
            ("Verminderde handvaardigheid", "Motorische / lichamelijke beperkingen"),
            ("Spierdystrofie", "Motorische / lichamelijke beperkingen"),
            ("RSI", "Motorische / lichamelijke beperkingen"),
            ("Tremor en Spasmen", "Motorische / lichamelijke beperkingen"),
            ("Quadriplegie of tetraplegie", "Motorische / lichamelijke beperkingen"),
            ("ADHD", "Cognitieve / neurologische beperkingen"),
            ("Autisme", "Cognitieve / neurologische beperkingen"),
            ("Dyslexie", "Cognitieve / neurologische beperkingen"),
            ("Dyscalculie", "Cognitieve / neurologische beperkingen"),
            ("Leerstoornis", "Cognitieve / neurologische beperkingen"),
            ("Geheugen beperking", "Cognitieve / neurologische beperkingen"),
            ("Multiple Sclerose", "Cognitieve / neurologische beperkingen"),
            ("Epilepsie", "Cognitieve / neurologische beperkingen"),
            ("Migraine", "Cognitieve / neurologische beperkingen")
        ]
        insert_statement = "INSERT INTO beperkingen (beperking_naam, beperking_categorie) VALUES (?, ?);"
        self.__execute_many_transaction_statement(insert_statement, beperkingen)
        print("✅ Beperkingen aangemaakt")
        
    def insert_organisaties(self):
        organisaties = [
            [
                'ZorgVitaal', 'Commercieel', 'www.zorginstelling.nl', 'Een toonaangevende zorginstelling in Nederland.',
                'Jan Jansen', 'info@zorginstelling.nl', hash_plain_text('zorg123'), '020-1234567', 'Gespecialiseerd in ouderenzorg en thuiszorg.', 'Nieuw'
            ],
            [
                'DataFocus', 'Commercieel', 'www.onderzoeksbureau.nl', 'Gespecialiseerd in marktonderzoek en data-analyse.',
                'Marie de Vries', 'contact@onderzoeksbureau.nl', hash_plain_text('onderzoek123'), '030-9876543', 'Wij werken voor grote bedrijven en overheden.', 'Goedgekeurd'
            ],
            [
                'Tech Solutions', 'Commercieel', 'www.techbedrijf.nl', 'Innovatieve oplossingen voor de toekomst.',
                'Ali Khan', 'sales@techbedrijf.nl', hash_plain_text('tech123'), '088-1234567', 'Wij ontwikkelen software en hardware voor diverse industrieën.', 'Afgekeurd'
            ],
            [
                'NVC', 'Commercieel', 'www.ovbedrijf.nl', 'Verantwoordelijk voor het openbaar vervoer in Nederland.',
                'Sara de Boer', 'info@ovbedrijf.nl', hash_plain_text('ov123'), '0900-9292', 'Wij streven naar toegankelijk OV voor iedereen.', 'Goedgekeurd'
            ],
            [
                'CultuurBrug', 'Non-profit', 'www.museumnederland.nl', 'Een organisatie die musea ondersteunt bij toegankelijkheid.',
                'Peter van der Meer', 'info@museumnederland.nl', hash_plain_text('museum123'), '070-1234567', 'Wij helpen musea toegankelijker te worden.', 'Goedgekeurd'
            ]
        ]
            
        insert_statement = """
        INSERT INTO organisaties (
            organisatie_naam, organisatie_type, website, beschrijving, contactpersoon, email, wachtwoord, telefoonnummer, overige_details, status
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?);
        """
        self.__execute_many_transaction_statement(insert_statement, organisaties)
        print("✅ Dummyorganisaties aangemaakt")
        
    def insert_onderzoeken(self):
        onderzoeken = [
            (
                'Gebruiksvriendelijkheid van websites voor slechtzienden', 'Goedgekeurd', 1, 'Onderzoek naar hoe websites beter toegankelijk gemaakt kunnen worden voor mensen met een visuele beperking.',
                '2023-04-15', '2023-10-15', 'Online', '', 1, '75 euro cadeaubon', 18, 55, 'Slechtziend', 2
            ),
            (
                'Toegankelijkheid van het OV voor rolstoelgebruikers', 'Nieuw', 0, 'Een studie naar de ervaringen van rolstoelgebruikers met het openbaar vervoer in Nederland.',
                '2023-05-01', '2023-11-01', 'Online', '', 0, 'Geen', 18, 67, 'Quadriplegie of tetraplegie', 2
            ),
            (
                'Effectiviteit van toegankelijke apps', 'Nieuw', 0, 'Onderzoek naar hoe apps beter ontworpen kunnen worden voor mensen met een cognitieve beperking.',
                '2023-06-01', '2023-12-01', 'Telefonisch', '', 1, 'toegankelijkheidspakket twv 100 euro', 45, 65, 'Dyslexie', 2
            ),
            (
                'Toegankelijkheid van musea voor doven en slechthorenden', 'Afgekeurd', 0, 'Een onderzoek naar hoe musea hun tentoonstellingen toegankelijker kunnen maken voor doven en slechthorenden.',
                '2023-07-01', '2024-01-01', 'Fysiek', 'Groningen', 0, 'Geen', 18, 75, 'Slechthorend', 5
            )
        ]
        insert_statement = """
        INSERT INTO onderzoeken (
            titel, status, beschikbaar, beschrijving, begindatum, einddatum, onderzoek_type, locatie, met_beloning, beloning, leeftijd_doelgroep_van, leeftijd_doelgroep_tot, beperking, organisatie_id
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?);
        """
        self.__execute_many_transaction_statement(insert_statement, onderzoeken)
        print("✅ Dummyonderzoeken aangemaakt")
      
    def insert_gebruikers(self):
        gebruikers = [
            ['Veron', '', 'Wormeester', '1985-01-01', 'Man', '2573BM', '0612345678', 'veron@gmail.com', hash_plain_text('veron'), '', 'Email', 'Veron Wormeester is een beheerder', '',  '', '', 'Goedgekeurd', 1, 1, 0, '', '', ''],
            ['Karlijn', '', 'Hermens', '1985-05-05', 'Vrouw', '5678CD', '0612345680', 'karlijn@gmail.com', hash_plain_text('karlijn'), 'Bril', 'Telefonisch', 'Karlijn Hermens is een ervaringsdeskundige met een visuele beperking', 'Fysiek', '', 'Ochtend, Middag', 'Goedgekeurd', 0, 1, 0, '', '', ''],
            ['Alice', 'de', 'Vries', '1995-10-10', 'Vrouw', '9101EF', '0612345682', 'alice@gmail.com', hash_plain_text('alice'), 'Gehoorapparaat', 'Email', 'Alice de Vries is een slechthorende ervaringsdeskundige', 'Fysiek, Online', 'Doof zonder gehoorapparaat', '', 'Nieuw', 0, 1, 1, 'Bob de Vries', 'bob@gmail.com', '0612345683'],
            ['Bob', '', 'Jansen', '1980-12-12', 'Man', '1121GH', '0612345684', 'bob@gmail.com', hash_plain_text('bob'), '', 'Email', 'Bob Jansen is een ervaringsdeskundige (die functioneert als begeleider voor iemand met een beperking)', 'Fysiek, Online, Telefonisch', '', '', 'Afgekeurd', 0, 1, 0, '', '', '']
        ]
            
        insert_statement = """
        INSERT INTO gebruikers (
            voornaam, tussenvoegsel, achternaam, geboortedatum, geslacht, postcode, telefoonnummer, email, wachtwoord, hulpmiddelen, contact_voorkeur, introductie, onderzoektype_voorkeur, bijzonderheden_beperkingen, bijzonderheden_beschikbaarheid, status, beheerder, voorwaarden_akkoord, heeft_voogd, naam_voogd, email_voogd, telefoonnummer_voogd
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?);
        """
        self.__execute_many_transaction_statement(insert_statement, gebruikers)
        print("✅ Dummygebruikers aangemaakt")
        
    def insert_gebruiker_onderzoek(self):
        gebruiker_onderzoek = (2, 2, 'Nieuw')
        insert_statement = "INSERT INTO gebruiker_onderzoek (onderzoek_id, gebruiker_id, status) VALUES (?, ?, ?);"
        self.__execute_transaction_statement(insert_statement, gebruiker_onderzoek)
        print("✅ Gebruiker_onderzoek aangemaakt")
        
    def insert_gebruiker_beperking(self):
        gebruiker_beperking = [
            (2, 5),
            (2, 6)
        ]
        insert_statement = "INSERT INTO gebruiker_beperking (gebruiker_id, beperking_id) VALUES (?, ?);"
        self.__execute_many_transaction_statement(insert_statement, gebruiker_beperking)
        print("✅ Gebruiker_beperking aangemaakt")
        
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
from models.model import Model
from utils import verify_plain_text, hash_plain_text

class UserModel(Model):
    
    def check_user_login(self, email, password, role):
        query = """
        SELECT *
        FROM gebruikers
        WHERE email = ?
        """
        
        if role == "admin":
            query += " AND beheerder = 1;"
        else:
            query += ";"
            
        result = self.fetch_one(query, email)
        if result:
            if verify_plain_text(password, result["wachtwoord"]):
                return result
        return None

    def create_user(self, email, wachtwoord, voornaam, tussenvoegsel, achternaam, geboortedatum, geslacht, postcode, telefoonnummer, introductie, beperkingen, hulpmiddelen, contact_voorkeur, onderzoektype_voorkeur, heeft_voogd, naam_voogd, email_voogd, telefoonnummer_voogd, voorwaarden_akkoord):
        wachtwoord = hash_plain_text(wachtwoord)
        
        query = """
        INSERT INTO gebruikers (email, wachtwoord, voornaam, tussenvoegsel, achternaam, geboortedatum, geslacht, postcode, telefoonnummer, introductie, hulpmiddelen, contact_voorkeur, onderzoektype_voorkeur, heeft_voogd, naam_voogd, email_voogd, telefoonnummer_voogd, voorwaarden_akkoord)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """

        return self.insert_one(query, email, wachtwoord, voornaam, tussenvoegsel, achternaam, geboortedatum, geslacht, postcode, telefoonnummer, introductie, hulpmiddelen, contact_voorkeur, onderzoektype_voorkeur, heeft_voogd, naam_voogd, email_voogd, telefoonnummer_voogd, voorwaarden_akkoord)

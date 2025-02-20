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
    
    def create_user(self, email, wachtwoord, voornaam, tussenvoegsel, achternaam, geboortedatum, geslacht, postcode, telefoonnummer, introductie, beperkingen, hulpmiddelen, contact_voorkeur, onderzoektype_voorkeur, heeft_voogd, naam_voogd, email_voogd, telefoonnummer_voogd, status, voorwaarden_akkoord):
        wachtwoord = hash_plain_text(wachtwoord)

        query = """
        INSERT INTO gebruikers (email, wachtwoord, voornaam, tussenvoegsel, achternaam, geboortedatum, geslacht, postcode, telefoonnummer, introductie, hulpmiddelen, contact_voorkeur, onderzoektype_voorkeur, heeft_voogd, naam_voogd, email_voogd, telefoonnummer_voogd, status, voorwaarden_akkoord)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """
        
        success, user_id = self.insert_one_return_id(query, email, wachtwoord, voornaam, tussenvoegsel, achternaam, geboortedatum, geslacht, postcode, telefoonnummer, introductie, hulpmiddelen, contact_voorkeur, onderzoektype_voorkeur, heeft_voogd, naam_voogd, email_voogd, telefoonnummer_voogd, status, voorwaarden_akkoord)
        if not success:
            return False
        
        # link user to beperkingen
        query = """
        INSERT INTO gebruiker_beperking (gebruiker_id, beperking_id)
        VALUES (?, ?)
        """
        for beperking in beperkingen:
            resp = self.insert_one(query, user_id, beperking)
            if not resp:
                return False
        return True

    def get_user(self, **kwargs):
        user_email = kwargs.get("user_email")
        query = """
                SELECT *
                FROM gebruikers
                WHERE email = ?
                """
        return self.fetch_one(query, user_email)
    
    def get_all_user(self, **kwargs):
        pass
    
    def update_user(self, **kwargs):
        pass
    
    def delete_user(self, **kwargs):
        pass

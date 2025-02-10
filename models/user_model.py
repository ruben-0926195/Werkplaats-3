from models.model import Model
from utils import verify_plain_text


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

    # Please refactor
    def add_user(self, email, password, first_name, middle_name, last_name, birthdate, gender, postalcode, telephone, introduction, disabilities, tools, contact_preference, research_type, has_guardian, guardian_name, guardian_email, guardian_phone, accept_tos):
        query = """
        INSERT INTO gebruikers (email, wachtwoord, voornaam, tussenvoegsel, achternaam, geboortedatum, geslacht, postcode, telefoonnummer, introductie, hulpmiddelen, contactvoorkeur, voogd, voogd_naam, voogd_email, voogd_telefoon, accept_tos, status_id, beheerder)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?);
        """

        return self.insert_one(query, email, password, first_name, middle_name, last_name, birthdate, gender, postalcode, telephone, introduction, tools, contact_preference, has_guardian, guardian_name, guardian_email, guardian_phone, accept_tos, 1, 0)
    
    def get_user(self, **kwargs):
        pass
    
    def get_all_user(self, **kwargs):
        pass
    
    def update_user(self, **kwargs):
        pass
    
    def delete_user(self, **kwargs):
        pass
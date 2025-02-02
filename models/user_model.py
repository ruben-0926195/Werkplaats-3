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

    def create_user(self, email, password, first_name, middle_name, last_name, birthdate, gender, postalcode):
        query = """
        INSERT INTO gebruikers (email, wachtwoord, voornaam, tussenvoegsel, achternaam, geboortedatum, geslacht, postcode)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?);
        """
        result = self.execute(query, email, password, first_name, middle_name, last_name, birthdate, gender, postalcode)
        return result
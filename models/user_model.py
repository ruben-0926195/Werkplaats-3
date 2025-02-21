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

    def get_user(self, **kwargs):
        user_id = kwargs.get("user_id")
        role = kwargs.get("role")

        if role == "admin":
            query = "SELECT * FROM gebruikers WHERE gebruiker_id = ?;"
            return self.fetch_one(query, user_id)
        return None

    def get_all_user(self, **kwargs):
        role = kwargs.get("role")

        if role == "admin":
            query = """
              SELECT * FROM gebruikers;
            """
            result = self.fetch_all(query)
            return result

    def create_user(self, data):
        email = data.get("email")
        wachtwoord = data.get("wachtwoord")
        voornaam = data.get("voornaam")
        tussenvoegsel = data.get("tussenvoegsel") or None
        achternaam = data.get("achternaam")
        geboortedatum = data.get("geboortedatum")
        geslacht = data.get("geslacht")
        postcode = data.get("postcode")
        telefoonnummer = data.get("telefoonnummer")
        introductie = data.get("introductie")
        hulpmiddelen = data.get("hulpmiddelen")
        contact_voorkeur = data.get("contact_voorkeur")
        onderzoektype_voorkeur = data.get("onderzoektype_voorkeur", None)
        heeft_voogd = data.get("heeft_voogd")
        naam_voogd = data.get("naam_voogd") if heeft_voogd else None
        email_voogd = data.get("email_voogd")  if heeft_voogd else None
        telefoonnummer_voogd = data.get("telefoonnummer_voogd")  if heeft_voogd else None
        status = "Nieuw"
        voorwaarden_akkoord = data.get("voorwaarden_akkoord")

        query = """
        INSERT INTO gebruikers
        (email,
        wachtwoord,
        voornaam,
        tussenvoegsel,
        achternaam,
        geboortedatum,
        geslacht,
        postcode,
        telefoonnummer,
        introductie,
        hulpmiddelen,
        contact_voorkeur,
        onderzoektype_voorkeur,
        heeft_voogd,
        naam_voogd,
        email_voogd,
        telefoonnummer_voogd,
        status,
        voorwaarden_akkoord)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """
        
        return self.insert_one(query,
                                email, hash_plain_text(wachtwoord), voornaam, tussenvoegsel, achternaam,
                                geboortedatum, geslacht, postcode, telefoonnummer, introductie,
                                hulpmiddelen, contact_voorkeur, onderzoektype_voorkeur, heeft_voogd, naam_voogd,
                                email_voogd, telefoonnummer_voogd, status, voorwaarden_akkoord)
    
    def update_user(self, **kwargs):
        pass
    
    def delete_user(self, **kwargs):
        pass

    def add_user_disabilities(self, user_id, beperkingen):
        query = """
        INSERT INTO gebruiker_beperking
        (gebruiker_id,
        beperking_id)
        VALUES (?, ?)
        """
        
        gebruiker_beperkingen = [(user_id, beperking_id) for beperking_id in beperkingen]
        return self.insert_many(query, gebruiker_beperkingen)
from models.model import Model
from utils import generate_api_key, hash_plain_text, verify_plain_text


class OrganizationModel(Model):
    
    def validate_api_key(self, api_key):
        query = """
               SELECT *
               FROM organisaties
               WHERE api_key = ?;
               """
        return self.fetch_one(query, api_key)
    
    def check_organization_login(self, email, password):
        query = """
        SELECT *
        FROM organisaties
        WHERE email = ?;
        """
        
        result = self.fetch_one(query, email)
        if result:
            if verify_plain_text(password, result["wachtwoord"]):
                return result
        return None

    def validate_api_key(self, api_key):
        query = """
               SELECT organisatie_id
               FROM organisaties
               WHERE api_key = ?;
               """
        return self.fetch_one(query, api_key)

    def get_organization(self, organization_id):
        query = """
        SELECT naam, organisatie_type, website, beschrijving, contactpersoon, email, telefoonnummer
        FROM organisaties
        WHERE organisatie_id = ?;
        """
        return self.fetch_one(query, organization_id)

    def get_organizations(self):
        query = """
           SELECT naam, organisatie_type, website, beschrijving, contactpersoon, email, telefoonnummer
           FROM organisaties;
           """
        return self.fetch_all(query)

    def create_organization(self, name, organisatie_type, website, description, contact_person, email, telephone_number, status_id, password):

        api_key = generate_api_key()

        password = hash_plain_text(password)

        query = """
            INSERT INTO organisaties (naam, organisatie_type, website, beschrijving, contactpersoon, email, telefoonnummer, status_id, wachtwoord, api_key)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?);
        """
        return self.insert_one(query, name, organisatie_type, website, description, contact_person, email,
                                          telephone_number, status_id, password, api_key), api_key

    def update_organization(self, organization_id, data):
        query = """
            UPDATE organisaties
            SET organisatie_type = ?, website = ?, beschrijving = ?, contactpersoon = ?, 
                email = ?, telefoonnummer = ?, status_id = ?, wachtwoord = ?
            WHERE organisatie_id = ?;
        """
        params = (
            data.get("organisatie_type"), data.get("website"), data.get("beschrijving"),
            data.get("contactpersoon"), data.get("email"), data.get("telefoonnummer"),
            data.get("status_id"), data.get("wachtwoord"), organization_id
        )
        return self.execute_query(query, params)


    def delete_organization(self, organization_id):
        query = """DELETE FROM organisaties WHERE organisatie_id = ?;"""
        return self.delete(query, organization_id)
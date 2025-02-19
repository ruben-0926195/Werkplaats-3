from models.model import Model
from utils import hash_plain_text, verify_plain_text


class OrganizationModel(Model):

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

    def get_organization(self, organization_id):
        query = """
        SELECT *
        FROM organisaties
        WHERE organisatie_id = ?;
        """
        return self.fetch_one(query, organization_id)

    def get_all_organization(self, **kwargs):
        search_term = kwargs.get("search_term")
        sort_by = kwargs.get("sort_by")
        order = kwargs.get("order")
        args = None
        
        query = """
        SELECT *
        FROM organisaties
        """
        
        if search_term:
            query += """
            WHERE (
                LOWER(organisatie_id) LIKE LOWER(?)
                OR LOWER(organisatie_naam) LIKE LOWER(?)
                OR LOWER(organisatie_type) LIKE LOWER(?)
                OR LOWER(website) LIKE LOWER(?)
                OR LOWER(beschrijving) LIKE LOWER(?)
                OR LOWER(contactpersoon) LIKE LOWER(?)
                OR LOWER(email) LIKE LOWER(?)
                OR LOWER(telefoonnummer) LIKE LOWER(?)
                OR LOWER(overige_details) LIKE LOWER(?)
                OR LOWER(status) LIKE LOWER(?)
            )
            """
            args = [f"%{search_term}%"] * 10

        if sort_by:
            query += f"ORDER BY {sort_by} {order}"
                
        if args:
            return self.fetch_all(query, *args)
            
        return self.fetch_all(query)
        
    def create_organization(self, data):
        name = data.get("name")
        type = data.get("type")
        website = data.get("website")
        description = data.get("description")
        contact = data.get("contact")
        email = data.get("email")
        password = data.get("password")
        number = data.get("number")
        details = data.get("details")
        status = "Nieuw"

        query = """
                    INSERT INTO organisaties 
                    (organisatie_naam, 
                    organisatie_type, 
                    website, 
                    beschrijving, 
                    contactpersoon, 
                    email, 
                    wachtwoord, 
                    telefoonnummer, 
                    overige_details, 
                    status)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?);
                """
        return self.insert_one(query, 
                               name, type, website, description, contact, 
                               email, hash_plain_text(password), number, details, status)

    def update_organization(self, organization_id, data):
        name = data.get("name")
        type = data.get("type")
        website = data.get("website")
        description = data.get("description")
        contact = data.get("contact")
        email = data.get("email")
        password = data.get("password")
        number = data.get("number")
        details = data.get("details")

        query = """
                    UPDATE organisaties
                    SET 
                    organisatie_naam = ?,
                    organisatie_type = ?, 
                    website = ?, 
                    beschrijving = ?, 
                    contactpersoon = ?, 
                    email = ?, 
                    wachtwoord = ?, 
                    telefoonnummer = ?,
                    overige_details = ?
                    WHERE organisatie_id = ?;
                """
        return self.update(query, 
                           name, type, website, description, contact, 
                           email, hash_plain_text(password), number, details, organization_id)

    def delete_organization(self, organization_id):
        query = """
        DELETE FROM organisaties
        WHERE organisatie_id = ?;
        """
        return self.delete(query, organization_id)
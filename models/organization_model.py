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

    def get_organization(self, **kwargs):
        organization_id = kwargs.get("organization_id")
        role = kwargs.get("role")

        if role == "admin" or role == "organisatie":
            query = """
            SELECT *
            FROM organisaties
            WHERE organisatie_id = ?;
            """
            return self.fetch_one(query, organization_id)

    # def get_organizations(self, **kwargs):
    #     role = kwargs.get("role")
    #     search_term = kwargs.get("search_term")
    #
    #     if role == "admin":
    #         query = """
    #         SELECT *
    #         FROM organisaties
    #         """
    #         if search_term:
    #             query += """
    #             WHERE (
    #                 LOWER(organisatie_id) LIKE LOWER(?)
    #                 OR LOWER(organisatie_naam) LIKE LOWER(?)
    #                 OR LOWER(organisatie_type) LIKE LOWER(?)
    #                 OR LOWER(webiste) LIKE LOWER(?)
    #                 OR LOWER(beschrijving) LIKE LOWER(?)
    #                 OR LOWER(contactpersoon) LIKE LOWER(?)
    #                 OR LOWER(email) LIKE LOWER(?)
    #                 OR LOWER(telefoonnummer) LIKE LOWER(?)
    #                 OR LOWER(overige_details) LIKE LOWER(?)
    #                 OR LOWER(status) LIKE LOWER(?)
    #             )
    #             """
    #             args = [f"%{search_term}%"] * 11
    #             return self.fetch_all(query, *args)
    #         return self.fetch_all(query)

    def get_organizations(self, **kwargs):
        role = kwargs.get("role")
        search_term = kwargs.get("search_term")

        if role == "admin":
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
                    OR LOWER(webiste) LIKE LOWER(?)
                    OR LOWER(beschrijving) LIKE LOWER(?)
                    OR LOWER(contactpersoon) LIKE LOWER(?)
                    OR LOWER(email) LIKE LOWER(?)
                    OR LOWER(telefoonnummer) LIKE LOWER(?)
                    OR LOWER(overige_details) LIKE LOWER(?)
                    OR LOWER(status) LIKE LOWER(?)
                )
                """
                args = [f"%{search_term}%"] * 11
                return self.fetch_all(query, *args)
            return self.fetch_all(query)

    def create_organization(self, name, organisatie_type, website, description, contact_person, email, telephone_number, status_id, password):
        query = """
            INSERT INTO organisaties (naam, organisatie_type, website, beschrijving, contactpersoon, email, telefoonnummer, status_id, wachtwoord, api_key)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?);
        """
        return self.insert_one(query, name, organisatie_type, website, description, contact_person, email,
                                          telephone_number, status_id, hash_plain_text(password))

    def update_organization(self, organization_id, data):
        query = """
            UPDATE organisaties
            SET 
            organisatie_type = ?,
            website = ?, 
            beschrijving = ?, 
            contactpersoon = ?, 
            email = ?, 
            telefoonnummer = ?, 
            status_id = ?, 
            wachtwoord = ?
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
from models.model import Model


class OrganizationModel(Model):
    def get_organization(self, organization_id):
        query = """
        SELECT *
        FROM organisaties
        WHERE organisatie_id = ?;
        """
        return self.fetch_one(query, organization_id)

    def get_organizations(self):
        query = """
           SELECT *
           FROM organisaties;
           """
        return self.fetch_all(query)

    def create_organization(self, organisatie_type, website, description, contact_person, email, telephone_number, status_id, password):
        query = """
            INSERT INTO organisaties (organisatie_type, website, beschrijving, contactpersoon, email, telefoonnummer, status_id, wachtwoord)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?);
        """
        return self.insert_one(query, organisatie_type, website, description, contact_person, email,
                                          telephone_number, status_id, password)
    def delete_organization(self, organization_id):
        query = """DELETE FROM organisaties WHERE organisatie_id = ?;"""
        return self.delete(query, organization_id)
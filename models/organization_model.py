from models.model import Model


class OrganizationModel(Model):
    def get_organization(self, organization_id):
        query = """
        SELECT *
        FROM organisaties
        WHERE organisatie_id = ?;
        """
        result = self.fetch_one(query, organization_id)
        if result:
                return {
                    "data": result,
                    "message": "Organization found"
                }
        else:
            return {
                "data": None,
                "message": "Organization not found"
            }

    def get_organizations(self):
        query = """
           SELECT *
           FROM organisaties;
           """
        result = self.fetch_all(query)
        if result:
                return {
                    "data": result,
                    "message": "Organizations found"
                }
        else:
                return {
                    "data": None,
                    "message": "Organizations not found"
                }

    def create_organization(self, organisatie_type, website, description, contact_person, email, telephone_number, status_id, password):
        query = """
            INSERT INTO organisaties (organisatie_type, website, beschrijving, contactpersoon, email, telefoonnummer, status_id, wachtwoord)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?);
        """
        organization_id = self.insert_one(query, organisatie_type, website, description, contact_person, email,
                                          telephone_number, status_id, password)
        if organization_id:
            return {
                "data": {"organization_id": organization_id},
                "message": "Organization created successfully"
            }
        else:
            return {
                "data": None,
                "message": "An internal server error occurred"
            }

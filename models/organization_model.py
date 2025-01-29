from models.model import Model


class OrganizationModel(Model):
    def get_organization(self, organization_id):
        query = """
        SELECT *
        FROM organisaties
        WHERE organisatie_id = ?;
        """
        try:
            result = self.fetch_one(query, organization_id)
            if result:
                return {
                    "data": result,
                    "message": "Organization found"
                }, 200
            else:
                return {
                    "data": None,
                    "message": "Organization not found"
                }, 404
        except Exception:
            return {
                "data": None,
                "message": "An internal server error occurred"
            }, 500

    def get_organizations(self):
        query = """
           SELECT *
           FROM organisaties;
           """
        try:
            result = self.fetch_all(query)
            if result:
                return {
                    "data": result,
                    "message": "Organization found"
                }, 200
            else:
                return {
                    "data": None,
                    "message": "Organization not found"
                }, 404
        except Exception:
            return {
                "data": None,
                "message": "An internal server error occurred"
            }, 500

    def create_organization(self, organisatie_type, website, description, contact_person, email, telephone_number, status_id, password):
        query = """
           INSERT INTO organisaties (organisatie_type, website, beschrijving, contactpersoon, email, telefoonnummer, status_id, wachtwoord)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?);
           """
        try:
            organization_id = self.insert_one(query, organisatie_type, website, description, contact_person, email, telephone_number, status_id, password)
            return {
                "data": {"organization_id": organization_id},
                "message": "Organization created successfully"
            }, 201
        except Exception:
            return {
                "data": None,
                "message": "An internal server error occurred"
            }, 500
import requests
import json

BASE_URL = "http://localhost:5000"

test_users = [
    {"email": "veron@gmail.com", "password": "veron", "role": "admin"},
    {"email": "karlijn@gmail.com", "password": "karlijn", "role": "ervaringsdeskundige"},
    {"email": "alice@gmail.com", "password": "alice", "role": "ervaringsdeskundige"},
    {"email": "bob@gmail.com", "password": "bob", "role": "ervaringsdeskundige"}
]

test_organizations = [
    {"email": "info@zorginstelling.nl", "password": "zorg123", "role": "organisatie"},
    {"email": "contact@onderzoeksbureau.nl", "password": "onderzoek123", "role": "organisatie"},
    {"email": "sales@techbedrijf.nl", "password": "tech123", "role": "organisatie"},
    {"email": "info@ovbedrijf.nl", "password": "ov123", "role": "organisatie"},
    {"email": "info@museumnederland.nl", "password": "museum123", "role": "organisatie"}
]


def test_login(url, credentials):
    
    response = requests.post(url, data=json.dumps(credentials), headers={"Content-Type": "application/json"})
    
    if response.status_code == 200:
        print(f"✅ Login successful for {credentials['email']} ({credentials['role']})")
        print(f"Redirect to: {response.json().get('redirect')}")
    else:
        print(f"❌ Login failed for {credentials['email']} ({credentials['role']}): {response.status_code} {response.json().get('message')}")


if __name__ == "__main__":
    url = f"{BASE_URL}/auth/login"
    
    print("Testing user logins:")
    for user in test_users:
        test_login(url, user)

    print("\nTesting organization logins:")
    for org in test_organizations:
        test_login(url, org)

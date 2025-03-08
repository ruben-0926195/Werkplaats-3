import random
from faker import Faker
from faker.providers import DynamicProvider
from utils import hash_plain_text

organisatie_typen = DynamicProvider(
     provider_name="organisatie_type",
     elements=["Commericeel", "Non-profit"],
)

onderzoek_typen = DynamicProvider(
     provider_name="onderzoek_type",
     elements=["Fysiek", "Online", "Telefonisch"],
)

status_typen_ex_o = DynamicProvider(
     provider_name="status_type_ex_o",
     elements=["Nieuw", "Goedgekeurd", "Afgekeurd"],
)

status_typen_inc_o = DynamicProvider(
     provider_name="status_type_inc_o",
     elements=["Nieuw", "Goedgekeurd", "Afgekeurd", "Gesloten"],
)

beloningen = DynamicProvider(
     provider_name="beloning",
     elements=["Freefiddy", "10 euro", "25 euro", "50 euro", "75 euro"],
)

voorkeuren_benadering = DynamicProvider(
     provider_name="voorkeur_benadering",
     elements=["E-mail", "Telefonisch"],
)

beschikbaarheden = DynamicProvider(
     provider_name="beschikbaarheid",
     elements=["Ochtend", "Middag", "Avond", "Ochtend, Middag", "Ochtend, Avond", "Middag, Avond", "Ochtend, Middag, Avond"],
)

beperkingen = DynamicProvider(
     provider_name="beperking",
     elements=["Doof", "Blind"],
)

beperkingen = DynamicProvider(
     provider_name="beperking",
     elements=["Doof", "Blind"],
)

tussenvoegsels = DynamicProvider(
     provider_name="tussenvoegsel",
     elements=["", "de"],
)

geslachten = DynamicProvider(
     provider_name="geslacht",
     elements=["Man", "Vrouw"],
)

hulpmiddelen = DynamicProvider(
     provider_name="hulpmiddel",
     elements=["", "Gehoorapparaat", "Schermlezer"],
)

fake = Faker("nl_NL")

fake.add_provider(organisatie_typen)
fake.add_provider(onderzoek_typen)
fake.add_provider(status_typen_ex_o)
fake.add_provider(status_typen_inc_o)
fake.add_provider(beloningen)
fake.add_provider(voorkeuren_benadering)
fake.add_provider(beschikbaarheden)
fake.add_provider(beperkingen)
fake.add_provider(tussenvoegsels)
fake.add_provider(geslachten)
fake.add_provider(hulpmiddelen)

def research_title():
    first_word = random.choice(["visuele beperking", "auditieve beperking"])
    return f"{fake.word()}-{first_word}-{random.randint(1, 100)}"

def create_orgs():
    organisaties = []
    unique_urls = set()
    for _ in range(30):
        url = fake.url()
        while url in unique_urls:
            url = fake.url()
        unique_urls.add(url)
        
    demo_organisatie = (
        fake.company(),
        fake.organisatie_type(),                    
        fake.url(),
        fake.paragraph(nb_sentences=3),
        fake.name(),
        "demo@organisatie.nl",
        hash_plain_text("demo123"),
        fake.phone_number(),
        fake.sentence(nb_words=10),
        "Goedgekeurd"
    )
    organisaties.append(demo_organisatie)
    
    for url in unique_urls:
        organisatie = (
            fake.company(),               
            fake.organisatie_type(),                    
            url, 
            fake.paragraph(nb_sentences=3),
            fake.name(),
            fake.email(),
            fake.password(length=10),
            fake.phone_number(),
            fake.sentence(nb_words=10),
            "Nieuw"
        )
        organisaties.append(organisatie)
    return organisaties
    
def create_new_research():
    nieuwe_onderzoeken = []
    for _ in range(50):
        onderzoek = (
            research_title(),               
            "Nieuw",                    
            0, 
            fake.paragraph(nb_sentences=3),
            str(fake.date_between(start_date="+3w", end_date="+6w")),
            str(fake.date_between(start_date="+7w", end_date="+11w")),
            fake.onderzoek_type(),
            fake.province(),
            1,
            fake.beloning(),
            random.randint(18, 30),
            random.randint(67, 80),
            fake.beperking(),
            1
        )
        nieuwe_onderzoeken.append(onderzoek)
    return nieuwe_onderzoeken
    
def create_approved_research():
    goedgekeurde_onderzoeken = []
    for _ in range(100):
        vb_onderzoek = (
            f"{fake.word()}-visuele beperking-{random.randint(1, 100)}",               
            "Goedgekeurd",                    
            1, 
            fake.paragraph(nb_sentences=3),
            str(fake.date_between(start_date="+2w", end_date="+5w")),
            str(fake.date_between(start_date="+6w", end_date="+10w")),
            fake.onderzoek_type(),
            fake.province(),
            1,
            fake.beloning(),
            random.randint(18, 30),
            random.randint(67, 80),
            "Blind",
            1
        )
        goedgekeurde_onderzoeken.append(vb_onderzoek)
        
    for _ in range(100):
        ab_onderzoek = (
            f"{fake.word()}-auditieve beperking-{random.randint(1, 100)}",               
            "Goedgekeurd",                    
            1, 
            fake.paragraph(nb_sentences=3),
            str(fake.date_between(start_date="+2w", end_date="+5w")),
            str(fake.date_between(start_date="+6w", end_date="+10w")),
            fake.onderzoek_type(),
            fake.province(),
            1,
            fake.beloning(),
            random.randint(18, 30),
            random.randint(67, 80),
            "Doof",
            1
        )
        goedgekeurde_onderzoeken.append(ab_onderzoek)
    return goedgekeurde_onderzoeken
    
def create_rejected_research():
    afgekeurde_onderzoeken = []
    for _ in range(30):
        onderzoek = (
            research_title(),               
            "Afgekeurd",                    
            0, 
            fake.paragraph(nb_sentences=3),
            str(fake.date_between(start_date="+2w", end_date="+5w")),
            str(fake.date_between(start_date="+6w", end_date="+10w")),
            fake.onderzoek_type(),
            fake.province(),
            1,
            fake.beloning(),
            random.randint(18, 30),
            random.randint(67, 80),
            fake.beperking(),
            1
        )
        afgekeurde_onderzoeken.append(onderzoek)
    return afgekeurde_onderzoeken
    
def create_closed_research(): 
    gesloten_onderzoeken = []
    for _ in range(15):
        onderzoek = (
            research_title(),               
            "Gesloten",                    
            0, 
            fake.paragraph(nb_sentences=3),
            str(fake.date_between(start_date="-20w", end_date="-16w")),
            str(fake.date_between(start_date="-15w", end_date="-10w")),
            fake.onderzoek_type(),
            fake.province(),
            1,
            fake.beloning(),
            random.randint(18, 30),
            random.randint(67, 80),
            fake.beperking(),
            1
        )
        gesloten_onderzoeken.append(onderzoek)
    return gesloten_onderzoeken

def create_users():
    ervaringsdeskundigen = []
    demo_beheerder = (
        fake.first_name(),
        fake.tussenvoegsel(),
        fake.last_name(),
        str(fake.date_of_birth(minimum_age=18, maximum_age=30)),
        fake.geslacht(),
        fake.postcode(),
        fake.phone_number(),
        "demo@admin.nl",
        hash_plain_text("demo123"),
        "",
        "",
        fake.paragraph(nb_sentences=3),
        "",
        "",
        "",
        "Goedgekeurd",
        1,
        1,
        0,
        "",
        "",
        ""
    )
    ervaringsdeskundigen.append(demo_beheerder)
    
    demo_ervaringsdeskundige = (
        fake.first_name(),
        fake.tussenvoegsel(),
        fake.last_name(),
        str(fake.date_of_birth(minimum_age=18, maximum_age=30)),
        fake.geslacht(),
        fake.postcode(),
        fake.phone_number(),
        "demo@ervaringsdeskundige.nl",
        hash_plain_text("demo123"),
        fake.hulpmiddel(),
        fake.voorkeur_benadering(),
        fake.paragraph(nb_sentences=3),
        fake.onderzoek_type(),
        "",
        fake.beschikbaarheid(),
        "Goedgekeurd",
        0,
        1,
        0,
        "",
        "",
        ""
    )
    ervaringsdeskundigen.append(demo_ervaringsdeskundige)
    
    for _ in range(100):
        ervaringsdeskundige = (
            fake.first_name(),
            fake.tussenvoegsel(),
            fake.last_name(),
            str(fake.date_of_birth(minimum_age=18, maximum_age=80)),
            fake.geslacht(),
            fake.postcode(),
            fake.phone_number(),
            fake.email(),
            fake.password(length=10),
            fake.hulpmiddel(),
            fake.voorkeur_benadering(),
            fake.paragraph(nb_sentences=3),
            fake.onderzoek_type(),
            "",
            fake.beschikbaarheid(),
            "Nieuw",
            0,
            1,
            0,
            "",
            "",
            ""
        )
        ervaringsdeskundigen.append(ervaringsdeskundige)
    return ervaringsdeskundigen

def create_research_registrations():
    aanmeldingen = []
    onderzoek_ids = random.sample(range(51, 150), 20)
    for onderzoek_id in onderzoek_ids:
        aanmelding = (
            (onderzoek_id, 2, fake.status_type_ex_o())
        )
        aanmeldingen.append(aanmelding)
    return aanmeldingen

def create_user_disabilities():
    gebruiker_beperkingen = []
    demo_ervaringsdeskundige_beperking = (
        (2, 4)
    )
    gebruiker_beperkingen.append(demo_ervaringsdeskundige_beperking)
    for i in range(3, 103):
        gebruiker_beperking = (
            (i, random.choice([1, 4]))
        )
        gebruiker_beperkingen.append(gebruiker_beperking)
    return gebruiker_beperkingen
class ResearchDetails {
    constructor(researchDetails) {
        this.researchDetails = researchDetails;
        this.researchId =  window.location.pathname.split('/').pop();
        this.delay = Math.max(1000, parseInt(researchDetails.dataset.delay, 10));
        this.sections = {
            research: document.querySelector('#research-info'),
        };
        this.init();
    }

    init() {
        this.fetchResearchData();

        setInterval(() => {
            this.fetchResearchData();
        }, this.delay);
    }

    renderResearchData(research) {
        this.sections.research.innerHTML = this.createTabContent({
            "Titel": research.titel,
            "Status": research.status,
            "Beschikbaar": research.beschikbaar ? 'Ja' : 'Nee',
            "Beschrijving": research.beschrijving,
            "Begindatum": research.begindatum,
            "Einddatum": research.einddatum,
            "Onderzoekstype": research.onderzoek_type,
            "Locatie": research.locatie,
            "Met Beloning": research.met_beloning ? 'Ja' : 'Nee',
            "Beloning": research.beloning || 'Geen opgegeven',
            "Leeftijd Doelgroep": `${research.leeftijd_doelgroep_van} - ${research.leeftijd_doelgroep_tot} jaar`,
            "Beperking": research.beperking || 'Geen opgegeven'
        });
    }

    fetchResearchData() {
        fetch(`/api/researches/${this.researchId}`)
            .then(response => response.json())
            .then(data => {
                if (data.redirect) {
                    window.location.href = data.redirect;
                }

                if (data.success && data.data) {
                    console.log(data)
                    this.renderResearchData(data.data);
                }
            })
            .catch(error => {
                console.error('Error fetching data:', error);
                this.renderErrorData();
            });
    }

    renderErrorData() {
        this.sections.research.innerHTML = '<p>Er is iets misgegaan bij het ophalen van de gegevens</p>';
    }

    // credits (Alex Wayne - Oct 30, 2021) src: https://stackoverflow.com/a/69782855
    createTabContent(data) {
        return Object.entries(data)
            .map(([key, value]) => `<p><strong>${key}</strong><br>${value}</p>`)
            .join('');
    }
}

document.addEventListener('DOMContentLoaded', () => {
    const researchContainer = document.querySelector('.research-container');
    if (researchContainer) {
        new ResearchDetails(researchContainer);
    }
});

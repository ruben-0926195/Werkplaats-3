import {showToast} from './util/utils.js'
class ResearchDetails {
    constructor() {
        this.researchData = null;
        this.researchId = window.location.pathname.split('/').pop();
        this.sections = {
            research: document.querySelector('#research-info'),
        };
        this.disabilityData = null
        this.init();
    }

    init() {
        this.fetchResearchData();
        this.fetchDisabilityData();

        const editButton = document.querySelector('#edit-button');
        if (!editButton) return;

        editButton.addEventListener('click', (e) => {
            e.preventDefault();
            this.toggleEdit();
        });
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
            "Locatie": research.locatie || 'Geen opgegeven',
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
                    this.renderResearchData(data.data);
                    this.researchData = data.data
                    console.log(this.researchData)
                }
            })
            .catch(error => {
                console.error('Error fetching data:', error);
                this.renderErrorData();
            });
    }

    fetchDisabilityData() {
        fetch(`/api/disabilities/`)
            .then(response => response.json())
            .then(data => {
                if (data.redirect) {
                    window.location.href = data.redirect;
                }

                if (data.success && data.data) {
                    this.disabilityData = data.data
                    console.log(this.disabilityData)
                }
            })
            .catch(error => {
                console.error('Error fetching data:', error);
            });
    }

    renderErrorData() {
        this.sections.research.innerHTML = '<p>Er is iets misgegaan bij het ophalen van de gegevens</p>';
    }

    renderErrorDataEdit() {
        this.sections.research.innerHTML = `
        <p>Er is iets misgegaan bij het bewerken van de gegevens.</p>
        <button id="go-back-button" class="btn btn-sm btn-primary fw-bold">
        <i class="fa-solid fa-arrow-left"></i>
        Terug naar gegevens
        </button>
    `;
        document.getElementById('edit-button').disabled = true;

        document.getElementById('go-back-button').addEventListener('click', () => {
            this.renderResearchData(this.researchData);
            document.getElementById('edit-button').disabled = false;
        });
    }

    // credits (Alex Wayne - Oct 30, 2021) src: https://stackoverflow.com/a/69782855
    createTabContent(data) {
        return Object.entries(data)
            .map(([key, value]) => `<p><strong>${key}</strong><br>${value}</p>`)
            .join('');
    }

    toggleEdit() {
        if (this.sections.research.querySelector('form')) {
            this.renderResearchData(this.researchData);
        } else {
            this.sections.research.innerHTML = `
        <form id="research-form" class="needs-validation">
            <div class="details p-4">
                <h4 class="mb-3">Onderzoeksgegevens</h4>
                <fieldset class="w-100">
                    <legend class="visually-hidden">Onderzoeksgegevens</legend>
                    <div class="d-flex flex-column gap-3 w-100">

                        <div class="d-flex flex-wrap gap-2">
                            <div class="flex-grow-1 col-sm-2">
                                <label for="title" class="form-label">Titel <span class="label-star-required">*</span></label>
                                <input id="title" type="text" name="title" class="form-control" value="${this.researchData?.titel || ''}" required>
                            </div>
                            <div class="flex-grow-1 col-sm-2">
                                <label for="status" class="form-label">Status <span class="label-star-required">*</span></label>
                                <select id="status" name="status" class="form-control" required>
                                    <option value="Nieuw" ${this.researchData?.status === 'Nieuw' ? 'selected' : ''}>Nieuw</option>
                                </select>
                            </div>
                        </div>

                        <div>
                            <label class="form-label">Beschikbaar <span class="label-star-required">*</span></label>
                            <div class="form-check form-check-inline">
                                <input class="form-check-input" type="radio" name="available" id="available_yes" value="ja" ${this.researchData?.beschikbaar == true ? 'checked' : ''} required>
                                <label class="form-check-label" for="available_yes">Ja</label>
                            </div>
                            <div class="form-check form-check-inline">
                                <input class="form-check-input" type="radio" name="available" id="available_no" value="nee" ${this.researchData?.beschikbaar == false ? 'checked' : ''} required>
                                <label class="form-check-label" for="available_no">Nee</label>
                            </div>
                        </div>

                        <div>
                            <label for="description" class="form-label">Beschrijving</label>
                            <textarea id="description" name="description" class="form-control" rows="2">${this.researchData?.beschrijving || ''}</textarea>
                        </div>

                        <div class="d-flex flex-wrap gap-2">
                            <div class="flex-grow-1 col-sm-2">
                                <label for="start-date" class="form-label">Begindatum <span class="label-star-required">*</span></label>
                                <input id="start-date" type="date" name="start_date" class="form-control" value="${this.researchData?.begindatum || ''}" required>
                            </div>
                            <div class="flex-grow-1 col-sm-2">
                                <label for="end-date" class="form-label">Einddatum <span class="label-star-required">*</span></label>
                                <input id="end-date" type="date" name="end_date" class="form-control" value="${this.researchData?.einddatum || ''}" required>
                            </div>
                        </div>
                    </div>
                </fieldset>

                <fieldset class="w-100">
                    <h4 class="mt-5 mb-3">Onderzoek Details</h4>
                    <legend class="visually-hidden">Onderzoek Details</legend>
                    <div class="d-flex flex-column gap-3 w-100">

                        <div>
                            <label for="research-type" class="form-label">Onderzoekstype</label>
                            <select id="research-type" name="research_type" class="form-control">
                                <option value="Online" ${this.researchData?.onderzoek_type === 'Online' ? 'selected' : ''}>Online</option>
                                <option value="Fysiek" ${this.researchData?.onderzoek_type === 'Fysiek' ? 'selected' : ''}>Fysiek</option>
                                <option value="Telefonisch" ${this.researchData?.onderzoek_type === 'Telefonisch' ? 'selected' : ''}>Telefonisch</option>
                            </select>
                        </div>

                        <div>
                            <label for="location" class="form-label">Locatie</label>
                            <input id="location" type="text" name="location" class="form-control" value="${this.researchData?.locatie || ''}">
                        </div>

                        <div>
                            <label class="form-label">Met beloning <span class="label-star-required">*</span></label>
                            <div class="form-check form-check-inline">
                                <input class="form-check-input" type="radio" name="rewarded" id="rewarded_yes" value="ja" ${this.researchData?.met_beloning == true ? 'checked' : ''} required>
                                <label class="form-check-label" for="rewarded_yes">Ja</label>
                            </div>
                            <div class="form-check form-check-inline">
                                <input class="form-check-input" type="radio" name="rewarded" id="rewarded_no" value="nee" ${this.researchData?.met_beloning == false ? 'checked' : ''} required>
                                <label class="form-check-label" for="rewarded_no">Nee</label>
                            </div>
                        </div>

                        <div>
                            <label for="reward" class="form-label">Beloning</label>
                            <input id="reward" type="text" name="reward" class="form-control" value="${this.researchData?.beloning || ''}">
                        </div>
                    </div>
                </fieldset>

                <fieldset class="w-100">
                    <h4 class="mt-5 mb-3">Doelgroep</h4>
                    <legend class="visually-hidden">Doelgroep</legend>
                    <div class="d-flex flex-column gap-3 w-100">

                        <div class="d-flex flex-wrap gap-2">
                            <div class="flex-grow-1 col-sm-2">
                                <label for="age-min" class="form-label">Leeftijd doelgroep van <span class="label-star-required">*</span></label>
                                <input id="age-min" type="number" name="age_min" class="form-control" value="${this.researchData?.leeftijd_doelgroep_van || ''}" required>
                            </div>
                            <div class="flex-grow-1 col-sm-2">
                                <label for="age-max" class="form-label">Leeftijd doelgroep tot <span class="label-star-required">*</span></label>
                                <input id="age-max" type="number" name="age_max" class="form-control" value="${this.researchData?.leeftijd_doelgroep_tot || ''}" required>
                            </div>
                        </div>
                                        
                        <div class="mb-3">
                            <label for="disability" class="form-label">Beperking</label>
                            <select id="disability" name="disability" class="form-control">
                                <option value="">Selecteer een beperking</option>
                                    ${this.disabilityData?.map(disability => `
                                <option value="${disability.beperking_naam}" 
                                    ${this.researchData?.beperking == disability.beperking_naam ? 'selected' : ''}>
                                    ${disability.beperking_naam}
                                </option>
                                `).join('')}
                            </select>
                        </div>

                    </div>
                </fieldset>
                
                <button type="submit" class="btn btn-sm btn-primary fw-bold" id="submit-button">
                <i class="fa-solid fa-floppy-disk"></i>
                    Opslaan
                </button>
                
            </div>
           
        </form>`;
        }
        document.getElementById('research-form').addEventListener('submit', (e) => {
            e.preventDefault();
            this.saveChanges();
        });
    }


    saveChanges() {
        const formData = new FormData(document.getElementById('research-form'));
        const data = {
            title: formData.get('title'),
            status: formData.get('status'),
            available: formData.get('available') === 'ja',
            description: formData.get('description'),
            start_date: formData.get('start_date'),
            end_date: formData.get('end_date'),
            research_type: formData.get('research_type'),
            location: formData.get('location'),
            with_reward: formData.get('rewarded') === 'ja',
            reward: formData.get('reward'),
            age_min: formData.get('age_min'),
            age_max: formData.get('age_max'),
            disability: formData.get('disability')
        };

        document.getElementById('edit-button').disabled = true;

        fetch(`/api/researches/${this.researchId}`, {
            method: 'PATCH',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(data),
        })
            .then(response => response.json())
            .then(data => {
                if (data.success) {
                    console.log('Updated research data:', this.researchData);
                    showToast('success', `${data.message}`, 5000);
                    this.fetchResearchData();
                } else {
                    console.error('Error saving data:', data.message);
                    showToast('danger', 'Er is iets fout gegaan bij het aanpassen van een onderzoek');
                    this.renderErrorDataEdit();
                }
            })
            .catch(error => {
                console.error('Error saving data:', error);
                this.renderErrorDataEdit();
                showToast('danger', 'Er is iets fout gegaan bij het aanpassen van een onderzoek');
            });
    }
}

document.addEventListener('DOMContentLoaded', () => {
    const researchContainer = document.querySelector('.research-container');
    if (researchContainer) {
        new ResearchDetails(researchContainer);
    }
});

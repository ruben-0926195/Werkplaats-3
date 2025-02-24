import { setFieldValue } from '../util/utils.js';

class UserProfile {
    constructor(profileContainer) {
        this.profileContainer = profileContainer;
        this.userId = profileContainer.dataset.userId;
        this.sections = {
            personal: document.querySelector('#personal-info'),
            contact: document.querySelector('#contact-info'),
            preferences: document.querySelector('#preferences'),
            guardian: document.querySelector('#guardian-info'),
        };
        this.guardianCheckbox = document.getElementById('has_guardian');
        this.guardianField = document.getElementById('guardian');
        this.init();
    }

    init() {
        this.fetchUserData();
        this.toggleGuardianField();
        this.guardianCheckbox.addEventListener('change', this.toggleGuardianField.bind(this));
    }

    fetchUserData() {
        fetch(`/api/users/${this.userId}`)
            .then(response => response.json())
            .then(data => {
                if (data.redirect)
                    window.location.href = data.redirect;
                else if (data.success && data.data)
                    this.renderUserData(data.data);
                else
                    this.renderErrorData();
            })
            .catch(error => {
                console.error('Error fetching data:', error);
                this.renderErrorData();
            });
    }

    renderErrorData() {
        Object.values(this.sections).forEach(section => {
            section.innerHTML = `<p>Er is iets misgegaan bij het ophalen van de gegevens</p>`;
        });
    }

    // fill in the form with the user data
    renderUserData(user) {
        setFieldValue('first-name', user.voornaam);
        setFieldValue('middle-name', user.tussenvoegsel);
        setFieldValue('last-name', user.achternaam);
        setFieldValue('birthdate', user.geboortedatum, 'date');
        setFieldValue('geslacht', user.geslacht, 'radio');
        this.setDisabilities(user.beperkingen);
        setFieldValue('disability-details', user.bijzonderheden);
        setFieldValue('tools', user.hulpmiddelen);
        setFieldValue('introduction', user.introductie);

        setFieldValue('postalcode', user.postcode);
        setFieldValue('tel', user.telefoonnummer);
        setFieldValue('email', user.email);

        // WIP contact voorkeur radio
        this.setResearchPreferences(user.onderzoektype_voorkeur);
        setFieldValue('availability', user.bijzonderheden_beschikbaarheid);

        // guardian
        this.setGuardianInfo(user);
    }

    // setFieldValue(id, value='', type='text') {
    //     const element = document.getElementById(id);
    //     if (element) {
    //         if (type == 'radio') {
    //             const radio = element.querySelector(`input[value="${value}"]`);
    //             radio.checked = true;
    //         } else if (type == 'checkbox') {
    //             const checkboxes = element.querySelectorAll(`input[value="${value}"]`);
    //             checkboxes.forEach(checkbox => checkbox.checked = true);
    //         } else {
    //             element.value = value;
    //         }
    //     }
    // }

    // fill in user disabilities
    setDisabilities(beperkingen = []) {
        const disabilities = document.getElementById('disabilities');
        const options = disabilities.querySelectorAll('option');
        options.forEach(option => {
            option.selected = beperkingen.includes(option.text);
        });
    }

    // fill in user research preference
    setResearchPreferences(preferences = '') {
        const preferenceList = preferences.split(', ');
        preferenceList.forEach(type => {
            const checkbox = document.querySelector(`input[name="onderzoektype_voorkeur"][value="${type}"]`);
            if (checkbox) checkbox.checked = true;
        });
    }

    // fill in guardian inputs if user has guardian
    setGuardianInfo(user) {
        if (user.heeft_voogd) {
            this.guardianCheckbox.checked = true;
            this.setFieldValue('guardian_name', user.naam_voogd);
            this.setFieldValue('guardian_email', user.email_voogd);
            this.setFieldValue('guardian_tel', user.telefoonnummer_voogd);
        }
    }

    // toggle guardian fields from showing based on checkbox
    toggleGuardianField() {
        const show = this.guardianCheckbox.checked;
        this.guardianField.style.display = show ? 'block' : 'none';
        
        const guardianInputs = this.guardianField.querySelectorAll('input');
        guardianInputs.forEach(input => {
            input.required = show;
            input.setAttribute('aria-required', show);
        });
    }
}

document.addEventListener('DOMContentLoaded', () => {
    const profileContainer = document.querySelector('.profile-container');
    new UserProfile(profileContainer);
});

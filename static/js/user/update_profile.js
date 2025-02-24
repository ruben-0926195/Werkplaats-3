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
        this.toggleGuardianField();
        this.guardianCheckbox.addEventListener('change', () => {
            this.toggleGuardianField();
        });
        this.fetchUserData();
    }

    fetchUserData() {
        fetch(`/api/users/${this.userId}`)
            .then(response => response.json())
            .then(data => {
                if (data.redirect) {
                    window.location.href = data.redirect;
                } else if (data.success && data.data) {
                    this.renderUserData(data.data);
                } else {
                    this.renderErrorData();
                }
            })
            .catch(error => {
                console.error('Error fetching data:', error);
                this.renderErrorData();
            });
    }

    renderErrorData() {
        Object.values(this.sections).forEach(section => {
            section.innerHTML = '<p>Er is iets misgegaan bij het ophalen van de gegevens</p>';
        });
    }

    // fill in the form with the user data
    renderUserData(user) {
        document.getElementById('first-name').value = user.voornaam || '';
        document.getElementById('middle-name').value = user.tussenvoegsel || '';
        document.getElementById('last-name').value = user.achternaam || '';
        document.getElementById('birthdate').value = user.geboortedatum || '';
        document.querySelector(`input[name="geslacht"][value="${user.geslacht}"]`).checked = true;
        const disabilities = document.getElementById('disabilities');
        const options = disabilities.querySelectorAll('option');
        options.forEach(option => {
            if (user.beperkingen.includes(option.text)) {
                option.selected = true;
            }
        }
        );        
        document.getElementById('disability-details').value = user.bijzonderheden || '';
        document.getElementById('tools').value = user.hulpmiddelen || '';
        document.getElementById('introduction').value = user.introductie || '';

        document.getElementById('postalcode').value = user.postcode || '';
        document.getElementById('tel').value = user.telefoonnummer || '';
        document.getElementById('email').value = user.email || '';

        document.querySelector(`input[name="contact_voorkeur"][value="${user.contact_voorkeur}"]`).checked = true;
        const preferences = user.onderzoektype_voorkeur.split(', ');
        preferences.forEach(type => {
            const checkbox = document.querySelector(`input[name="onderzoektype_voorkeur"][value="${type}"]`);
            if (checkbox) checkbox.checked = true;
        });
        document.getElementById('availability').value = user.bijzonderheden_beschikbaarheid || '';

        if (user.heeft_voogd) {
            this.guardianCheckbox.checked = true;
            this.toggleGuardianField();
            document.getElementById('guardian_name').value = user.naam_voogd || '';
            document.getElementById('guardian_email').value = user.email_voogd || '';
            document.getElementById('guardian_tel').value = user.telefoonnummer_voogd || '';
        }
    }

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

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

        this.init();
    }

    init() {
        this.fetchUserData();

        setInterval(() => {
            this.fetchData();
        }, this.delay);
    }

    fetchUserData() {
        fetch(`/api/users/${this.userId}`)
            .then(response => response.json())
            .then(data => {
                if (data.redirect)
                    window.location.href = data.redirect;

                if (data.success && data.data)
                    this.renderErrorData();
                    // this.renderUserData(data.data);
            })
            .catch(error => {
                console.error('Error fetching data:', error);
                this.renderErrorData();
            });
    }

    renderUserData(user) {
        this.sections.personal.innerHTML = this.getPersonalInfo(user);
        this.sections.contact.innerHTML = this.getContactInfo(user);
        this.sections.preferences.innerHTML = this.getPreferences(user);
        this.sections.guardian.innerHTML = this.getGuardianInfo(user);
    }

    renderErrorData() {
    
    }

    getPersonalInfo(user) {
        return `
            <p><strong>Naam</strong><br>${user.voornaam} ${user.tussenvoegsel || ''} ${user.achternaam}</p>
            <p><strong>Geboortedatum</strong><br>${user.geboortedatum}</p>
            <p><strong>Geslacht</strong><br>${user.geslacht}</p>
            <p><strong>Beperkingen</strong><br>${user.beperkingen}</p>
            <p><strong>Beperkingen</strong><br>${user.bijzonderheden_beperkingen || 'Geen opgegeven'}</p>
            <p><strong>Hulpmiddelen</strong><br>${user.hulpmiddelen || 'Geen opgegeven'}</p>
            <p><strong>Introductie</strong><br>${user.introductie || 'Geen opgegeven'}</p>
        `;
    }

    getContactInfo(user) {
        return `
            <p><strong>Postcode</strong><br>${user.postcode}</p>
            <p><strong>Telefoonnummer</strong><br>${user.telefoonnummer}</p>
            <p><strong>Email</strong><br>${user.email}</p>
        `;
    }

    getPreferences(user) {
        return `
            <p><strong>Contact voorkeur</strong><br>${user.contact_voorkeur}</p>
            <p><strong>Onderzoektype voorkeur</strong><br>${user.onderzoektype_voorkeur}</p>
            <p><strong>Beschikbaarheid</strong><br>${user.bijzonderheden_beschikbaarheid}</p>
        `;
    }

    getGuardianInfo(user) {
        if (!user.heeft_voogd) return '<p>Geen voogd opgegeven</p>';

        return `
            <p><strong>Naam Voogd</strong><br>${user.naam_voogd || 'Geen opgegeven'}</p>
            <p><strong>Email Voogd</strong><br>${user.email_voogd || 'Geen opgegeven'}</p>
            <p><strong>Telefoonnummer Voogd</strong><br>${user.telefoonnummer_voogd || 'Geen opgegeven'}</p>
        `;
    }
}

document.addEventListener('DOMContentLoaded', () => {
    const profileContainer = document.querySelector('.profile-container');
    new UserProfile(profileContainer);
});

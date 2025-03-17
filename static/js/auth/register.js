import { confirmModal } from '../util/utils.js';

(() => {
        'use strict';

        const form = document.getElementById('register-form');
        form.addEventListener('submit', event => {
            if (event.key === 'Enter' && event.target.type !== 'submit') {
                event.preventDefault();
                return;
            }

            if (!form.checkValidity()) {
                event.preventDefault();
                event.stopPropagation();
            } else {
                submitForm(event);
            }

            form.classList.add('was-validated');
        }, false);

        async function submitForm(event) {
            event.preventDefault();

            const form = event.target;
            const formData = new FormData(form);

            // Check if Terms of Service is accepted
            if (!formData.get('voorwaarden_akkoord'))
                return;

            // Extract data from the form
            const data = {
                email: formData.get('email'),
                wachtwoord: formData.get('wachtwoord'),
                voornaam: formData.get('voornaam'),
                tussenvoegsel: formData.get('tussenvoegsel') || null,
                achternaam: formData.get('achternaam'),
                geboortedatum: formData.get('geboortedatum'),
                geslacht: formData.get('geslacht'),
                postcode: formData.get('postcode'),
                telefoonnummer: formData.get('telefoonnummer'),
                introductie: formData.get('introductie'),
                beperkingen: formData.getAll('beperkingen'),
                hulpmiddelen: formData.get('hulpmiddelen'),
                contact_voorkeur: formData.get('contact_voorkeur'),
                onderzoektype_voorkeur: formData.getAll('onderzoektype_voorkeur').join(', '),
                heeft_voogd: formData.has('heeft_voogd'),
                naam_voogd: formData.get('naam_voogd'),
                email_voogd: formData.get('email_voogd'),
                telefoonnummer_voogd: formData.get('telefoonnummer_voogd'),
                voorwaarden_akkoord: formData.get('voorwaarden_akkoord') === 'on'
            };

            try {
                const response = await fetch('/api/users/', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify(data),
                });

                const result = await response.json();

                if (result.success) {
                    form.classList.remove('was-validated');
                    confirmModal({
                        title: 'Registratie voltooid',
                        message: 'Uw account moet eerst worden goedgekeurd voordat u kunt inloggen. U ontvangt een e-mail zodra de goedkeuring is voltooid.',
                        link: result.redirect,
                        confirmText: 'Ga naar login',
                        backdrop: 'static',
                        keyboard: false
                    });
                }
            } catch (error) {
                console.error('Error:', error);
            }
        }

        // handle guardian
        const birthdateInput = document.getElementById('birthdate');
        const guardianField = document.getElementById('guardian');
        const guardianCheckbox = document.getElementById('has_guardian');

        function toggleGuardianField(show) {
            guardianField.style.display = show ? 'block' : 'none';

            // input fields in guardianField are required when shown
            const guardianInputs = guardianField.querySelectorAll('input');
            guardianInputs.forEach(input => {
                input.required = show;
                input.setAttribute('aria-required', show);
            });
        }

        toggleGuardianField(guardianCheckbox.checked);

        birthdateInput.addEventListener('change', function () {
            const birthdateValue = new Date(birthdateInput.value);
            const age = new Date().getFullYear() - birthdateValue.getFullYear();
            if (age < 18) {
                guardianCheckbox.checked = true;
                guardianCheckbox.disabled = true;
                toggleGuardianField(true);
            } else {
                guardianCheckbox.checked = false;
                guardianCheckbox.disabled = false;
                toggleGuardianField(false);
            }
        });

        guardianCheckbox.addEventListener('change', function () {
            if (guardianCheckbox.disabled) {
                guardianCheckbox.checked = true;
            }
            toggleGuardianField(guardianCheckbox.checked);
        });
    }
)();
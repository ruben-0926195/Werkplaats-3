// TODO:
// - Redo submitForm

(() => {
        'use strict';

        const form = document.querySelector('.needs-validation');

        form.addEventListener('submit', event => {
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

            const accept_tos = document.getElementById('accept-tos').checked;
            if (!accept_tos)
                return

            const email = document.getElementById('email').value;
            const password = document.getElementById('password').value;
            const first_name = document.getElementById('first-name').value;
            const middle_name = document.getElementById('middle-name')?.value || '';
            const last_name = document.getElementById('last-name').value;
            const birthdate = document.getElementById('birthdate').value;
            const gender = document.querySelector('input[name="gender"]:checked')?.value;
            const postalcode = document.getElementById('postalcode').value;
            const telephone = document.getElementById('tel').value;
            const introduction = document.getElementById('introduction').value;
            const disabilities = [];
            document.querySelectorAll('input[name="disabilities"]:checked').forEach(disability => {
                disabilities.push(disability.value);
            });
            const tools = document.getElementById('tools').value;
            const contact_preference = document.querySelector('input[name="contact-preference"]:checked').value;
            const researchtype = [];
            document.querySelectorAll('input[name="researchtype"]:checked').forEach(type => {
                researchtype.push(type.value);
            });
            const has_guardian = document.getElementById('has_guardian').checked;
            if (has_guardian) {
                const guardian_name = document.getElementById('guardian-first-name').value;
                const guardian_email = document.getElementById('guardian-email').value;
                const guardian_phone = document.getElementById('guardian-phone').value;
            }

            // put them all in json
            const data = {
                email,
                password,
                first_name,
                middle_name,
                last_name,
                birthdate,
                gender,
                postalcode,
                telephone,
                introduction,
                disabilities,
                tools,
                contact_preference,
                researchtype,
                has_guardian
            };

            if (has_guardian) {
                data.guardian_name = guardian_name;
                data.guardian_email = guardian_email;
                data.guardian_phone = guardian_phone;
            }

            console.log(data);

            try {
                const response = await fetch('/registreren/', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({
                        email,
                        password,
                        first_name,
                        middle_name,
                        last_name,
                        birthdate,
                        gender,
                        postalcode
                    })
                });

                const data = await response.json();

                if (data.success) {
                    form.classList.remove('was-validated');
                    window.location.href = data.redirect;
                }
            } catch (error) {
                console.error('Error:', error);
            }
        }

        // handle guardian
        const birthdateInput = document.getElementById("birthdate");
        const guardianSection = document.getElementById("guardian");
        const guardianCheckbox = document.getElementById("has_guardian");

        function toggleGuardianSection(show) {
            guardianSection.style.display = show ? "block" : "none";
        }

        toggleGuardianSection(guardianCheckbox.checked);

        birthdateInput.addEventListener("change", function () {
            const birthdateValue = new Date(birthdateInput.value);
            const age = new Date().getFullYear() - birthdateValue.getFullYear();
            if (age < 18) {
                guardianCheckbox.checked = true;
                toggleGuardianSection(true);
            }
        });

        guardianCheckbox.addEventListener("change", function () {
            toggleGuardianSection(guardianCheckbox.checked);
        });
    }
)();
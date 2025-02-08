// TODO:
// - Redo submitForm

(() => {
        'use strict';

        const form = document.querySelector('form');

        form.addEventListener('submit', event => {
            if (event.key === "Enter" && event.target.type !== "submit") {
                event.preventDefault(); // Stop form submission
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
            if (!formData.get('accept_tos')) return;

            // Extract data from the form
            const data = {
                email: formData.get('email'),
                password: formData.get('password'),
                first_name: formData.get('first_name'),
                middle_name: formData.get('middle_name') || null,
                last_name: formData.get('last_name'),
                birthdate: formData.get('birthdate'),
                gender: formData.get('gender'),
                postalcode: formData.get('postalcode'),
                telephone: formData.get('tel'),
                introduction: formData.get('introduction'),
                disabilities: formData.getAll('disabilities'),
                tools: formData.get('tools'),
                contact_preference: formData.get('contact_preference'),
                research_type: formData.getAll('research_type'),
                has_guardian: formData.has('has_guardian'),
                accept_tos: formData.get('accept_tos'),
            };

            console.log("data.research_type: ", data.research_type);
            console.log(data);

            // If a guardian is present, add their details
            if (data.has_guardian) {
                data.guardian_name = formData.get('guardian-first-name');
                data.guardian_email = formData.get('guardian-email');
                data.guardian_phone = formData.get('guardian-phone');
            }

            try {
                const response = await fetch('/registreren/', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({data}),
                });

                const result = await response.json();

                if (result.success) {
                    form.classList.remove('was-validated');
                    // window.location.href = result.redirect;
                }
            } catch (error) {
                console.error('Error:', error);
            }
        }

        // handle guardian
        const birthdateInput = document.getElementById("birthdate");
        const guardianField = document.getElementById("guardian");
        const guardianCheckbox = document.getElementById("has_guardian");

        function toggleGuardianField(show) {
            guardianField.style.display = show ? "block" : "none";

            // input fields in guardianField are required when shown
            const guardianInputs = guardianField.querySelectorAll("input");
            guardianInputs.forEach(input => {
                input.required = show;
                input.setAttribute("aria-required", show);
            });
        }

        toggleGuardianField(guardianCheckbox.checked);

        birthdateInput.addEventListener("change", function () {
            const birthdateValue = new Date(birthdateInput.value);
            const age = new Date().getFullYear() - birthdateValue.getFullYear();
            if (age < 18) {
                guardianCheckbox.checked = true;
                toggleGuardianField(true);
            } else {
                guardianCheckbox.checked = false;
                toggleGuardianField(false);
            }
        });

        guardianCheckbox.addEventListener("change", function () {
            toggleGuardianField(guardianCheckbox.checked);
        });
    }
)();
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

        const email = document.getElementById('email').value;
        const password = document.getElementById('password').value;
        const first_name = document.getElementById('first-name').value;
        const middle_name = document.getElementById('middle-name').value;
        const last_name = document.getElementById('last-name').value;
        const birthdate = document.getElementById('birthdate').value;
        const gender = document.querySelector('input[name="gender"]:checked')?.value;
        const postalcode = document.getElementById('postalcode').value;

        try {
            const response = await fetch('/register', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ email, password, first_name, middle_name, last_name, birthdate, gender, postalcode })
            });

            const data = await response.json();

            if (data.success) {
                form.classList.remove('was-validated');
                document.getElementById('floatingInput').value = '';
                document.getElementById('floatingPassword').value = '';
                window.location.href = data.redirect;
            } else {
                document.getElementById('floatingInput').value = '';
                document.getElementById('floatingPassword').value = '';
            }
        } catch (error) {
            console.error('Error:', error);
        }
    }
})();
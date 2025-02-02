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

        const email = document.getElementById('floatingInput').value;
        const password = document.getElementById('floatingPassword').value;
        const role = document.querySelector('input[name="role"]:checked').value;

        try {
            const response = await fetch('/auth/login', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ email, password, role }),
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

document.addEventListener('DOMContentLoaded', function() {
    const radioButtons = document.querySelectorAll('input[name="role"]');
    const displayText = document.getElementById('login-role-text');

    radioButtons.forEach(radio => {
        radio.addEventListener('change', function() {
            displayText.textContent = this.value;
        });
    });
});
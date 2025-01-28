(() => {
    'use strict';

    const form = document.querySelector('.needs-validation');

    form.addEventListener('submit', event => {
        if (!form.checkValidity()) {
            event.preventDefault();
            event.stopPropagation();
        }

        form.classList.add('was-validated');
    }, false);
})();


document.addEventListener('DOMContentLoaded', function() {
    const radioButtons = document.querySelectorAll('input[name="login-role"]');
    const displayText = document.getElementById('login-role-text');

    radioButtons.forEach(radio => {
        radio.addEventListener('change', function() {
            displayText.textContent = this.value;
        });
    });
});
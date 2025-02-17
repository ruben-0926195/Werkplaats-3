(() => {
    const form = document.querySelector('.needs-validation');
    const message_401 = "The server could not verify that you are authorized to access the URL requested. You either supplied the wrong credentials (e.g. a bad password), or your browser doesn't understand how to supply the credentials required."
    const custom_message_401 = "Ongeldige inloggegevens"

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

        const email = document.querySelector('#floatingInput').value;
        const password = document.querySelector('#floatingPassword').value;
        const role = document.querySelector('input[name="role"]:checked').value;

        try {
            const response = await fetch('/login', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ email, password, role }),
            });

            const data = await response.json();

            if (data.success) {
                form.classList.remove('was-validated');
                document.querySelector('#floatingInput').value = '';
                document.querySelector('#floatingPassword').value = '';
                window.location.href = data.redirect;
            } else if (data.message !== message_401 || data.message !== custom_message_401){
                displayAuthMessage(data.message || 'Er ging iets mis tijdens het valideren van uw inlogpoging, probeer opnieuw.');
                form.classList.remove('was-validated');
            } else {
                displayLoginErrorMessage();
                document.querySelector('#floatingInput').value = '';
                document.querySelector('#floatingPassword').value = '';
            }
        } catch (error) {
            console.error('Error:', error);
            displayLoginErrorMessage('Er ging iets mis tijdens het valideren van uw inlogpoging, probeer opnieuw.');
        }
    }

    function displayAuthMessage(message) {
        document.querySelectorAll('.error-message').forEach(error => error.remove());

        const errorDiv = document.createElement('div');
        errorDiv.className = 'error-message alert alert-danger mt-3';
        errorDiv.textContent = message;

        const targetDiv = document.querySelector('.card.overflow-hidden.border-0.shadow');
        targetDiv.insertAdjacentElement('afterend', errorDiv);
    }

    function displayLoginErrorMessage() {
        document.querySelectorAll('.error-message').forEach(error => error.remove());

        const passwordError = document.createElement('div');
        passwordError.className = 'error-message alert alert-warning mt-3';
        passwordError.textContent = 'Voer uw wachtwoord opnieuw in.';
        passwordError.style.cursor = 'pointer';
        passwordError.addEventListener('click', () => {
            document.querySelector('#floatingPassword').focus();
        });

        const emailError = document.createElement('div');
        emailError.className = 'error-message alert alert-danger mt-3';
        emailError.textContent = 'Voer een geldig e-mailadres in.';
        emailError.style.cursor = 'pointer';
        emailError.addEventListener('click', () => {
            document.querySelector('#floatingInput').focus();
        });

        const targetDiv = document.querySelector('.card.overflow-hidden.border-0.shadow');
        targetDiv.insertAdjacentElement('afterend', passwordError);
        targetDiv.insertAdjacentElement('afterend', emailError);
    }
})();

document.addEventListener('DOMContentLoaded', () => {
    const radioButtons = document.querySelectorAll('input[name="role"]');
    const displayText = document.querySelector('#login-role-text');

    const updateDisplayText = (selectedValue) => {
        displayText.textContent = selectedValue;
    };

    radioButtons.forEach(radio => {
        radio.addEventListener('change', (event) => {
            updateDisplayText(event.target.value);
        });
    });

    const selectedRadio = document.querySelector('input[name="role"]:checked');
    if (selectedRadio) {
        updateDisplayText(selectedRadio.value);
    }
});
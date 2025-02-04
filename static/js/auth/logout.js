document.addEventListener('DOMContentLoaded', () => {
    const logout = document.querySelector('#logout');
    if (logout) {
        logout.addEventListener('click', (event) => {
            event.preventDefault();
            logoutRequest();
        });
    }
});

async function logoutRequest() {
    try {
        const response = await fetch('/logout', {
            method: 'POST'
        });
        
        const data = await response.json();
        if (data.success) {
            window.location.href = data.redirect;
        }
    } catch (error) {
        console.error('Er ging iets mis tijdens het uitloggen: ', error);
    }
}
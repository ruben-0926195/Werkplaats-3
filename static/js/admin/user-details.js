document.addEventListener('DOMContentLoaded', async function () {
    const userId = new URLSearchParams(window.location.search).get('id');
    if (!userId) {
        alert("Geen gebruiker ID opgegeven");
        window.location.href = '/dashboard';
        return;
    }

    const user = await fetchUserDetails(userId);
    if (user) {
        document.getElementById('user-name').textContent = `${user.voornaam} ${user.tussenvoegsel || ''} ${user.achternaam}`;
        document.getElementById('user-email').textContent = user.email;
        document.getElementById('user-status').textContent = user.status;
        document.getElementById('user-postcode').textContent = user.postcode || 'N/A';
        document.getElementById('user-contact').textContent = user.contact_voorkeur || 'N/A';

        // Display beperkingen (disabilities)
        document.getElementById('user-beperkingen').textContent = user.beperkingen && user.beperkingen.length > 0
            ? user.beperkingen.join(', ')
            : 'Geen beperkingen';
    } else {
        alert("Gebruiker niet gevonden");
        window.location.href = '/dashboard';
    }

    document.getElementById('back-btn').addEventListener('click', () => {
        window.history.back();
    });
});

async function fetchUserDetails(userId) {
    try {
        const response = await fetch(`/api/users/${userId}`);
        if (!response.ok) throw new Error("Fout bij ophalen van gegevens");
        const data = await response.json();
        return data.data;
    } catch (error) {
        console.error("Error:", error);
        return null;
    }
}
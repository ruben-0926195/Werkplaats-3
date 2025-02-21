// Retrieves a cookie value by name
function getCookie(name) {
    const value = `; ${document.cookie}`;
    const parts = value.split(`; ${name}=`);
    if (parts.length === 2) return parts.pop().split(';').shift();
}

// Performs a fetch request with authentication headers
async function fetchWithAuth(url, options = {}) {
    try {
        options.headers = {
            ...options.headers,
            'Authorization': `Bearer ${getCookie('access_token')}`,
            'X-CSRF-TOKEN': getCookie('csrf_access_token'),
            'Content-Type': 'application/json'
        };

        const response = await fetch(url, options);
        if (!response.ok) {
            console.error("HTTP error:", response.status);
            return null;
        }
        return response.json();
    } catch (error) {
        console.error("Fetch error:", error);
        return null;
    }
}

// Initializes the page on DOM content loaded
// Sets the active table from localStorage and updates menu buttons
document.addEventListener("DOMContentLoaded", function () {
    fetchUsersAndRender();
    fetchResearchAndRender();

    const savedTable = localStorage.getItem("activeTable") || "table1";

    document.querySelectorAll(".table-container table").forEach(table => {
        table.style.display = 'none';
    });

    const activeTable = document.getElementById(savedTable);
    if (activeTable) {
        activeTable.style.display = 'table';
    }

    document.querySelectorAll(".menu-item").forEach(button => button.classList.remove("active"));

    document.querySelectorAll(".menu-item").forEach(button => {
        if (button.textContent.includes(getButtonText(savedTable))) {
            button.classList.add("active");
        }
    });
});

// Fetches users and renders them in the first table
async function fetchUsersAndRender() {
    const data = await fetchWithAuth("/api/users/");
    if (data && data.data) {
        renderTable1(data.data);
    } else {
        document.querySelector("#table1 tbody").innerHTML = "<tr><td colspan='4'>Geen gebruikers gevonden</td></tr>";
    }
}

// Fetches research data and renders it in the second table
async function fetchResearchAndRender() {
    const userData = await fetchWithAuth("/api/users/");
    const researchData = await fetchWithAuth("/api/researches/");
    if (!userData || !researchData) return;

    const users = userData.data || [];
    const researches = researchData.data || [];
    const userMap = Object.fromEntries(users.map(user => [user.gebruiker_id, `${user.voornaam} ${user.tussenvoegsel || ''} ${user.achternaam}`]));

    const tbody = document.querySelector("#table2 tbody");
    tbody.innerHTML = researches
        .filter(res => res.status.toLowerCase() === "nieuw")
        .map(res => `<tr><td>${userMap[res.gebruiker_id] || 'Geen gekoppelde gebruiker'}</td><td>${res.titel}</td><td>${res.onderzoek_type}</td><td>${res.status}</td></tr>`)
        .join('') || "<tr><td colspan='5'>Geen nieuwe onderzoeken</td></tr>";
}

// Renders user data in the first table
function renderTable1(users) {
    const tbody = document.querySelector("#table1 tbody");
    tbody.innerHTML = "";

    const filteredUsers = users.filter(user => user.status.toLowerCase() === "nieuw");

    if (filteredUsers.length === 0) {
        tbody.innerHTML = "<tr><td colspan='4'>Geen nieuwe gebruikers gevonden</td></tr>";
        return;
    }

    filteredUsers.forEach(user => {
        const row = document.createElement("tr");
        row.innerHTML = `
            <td>${user.voornaam} ${user.tussenvoegsel || ""} ${user.achternaam}</td>
            <td>${user.email}</td>
            <td>${user.status}</td>
        `;
        tbody.appendChild(row);
    });
}

// Renders research data in the second table
function renderTable2(researches) {
    const tbody = document.querySelector("#table2 tbody");
    tbody.innerHTML = "";

    const filteredResearches = researches.filter(research => research.status.toLowerCase() === "nieuw");

    if (filteredResearches.length === 0) {
        tbody.innerHTML = "<tr><td colspan='5'>Geen nieuwe onderzoeken gevonden</td></tr>";
        return;
    }

    filteredResearches.forEach(research => {
        const row = document.createElement("tr");
        row.innerHTML = `
            <td>${research.gebruiker}</td>
            <td>${research.titel}</td>
            <td>${research.onderzoek_type}</td>
            <td>${research.status}</td>
        `;
        tbody.appendChild(row);
    });
}

// Switches between tables based on user selection
function switchTable(tableId, btn) {
    document.querySelectorAll(".table-container table").forEach(table => {
        table.style.display = 'none';
    });
    document.getElementById(tableId).style.display = 'table';
    document.querySelectorAll(".menu-item").forEach(button => button.classList.remove("active"));
    btn.classList.add("active");
    localStorage.setItem("activeTable", tableId);
}

// Retrieves the display name for a table based on its ID
function getButtonText(tableId) {
    const mapping = {
        "table1": "Overzicht nieuw geregistreerd",
        "table2": "Overzicht onderzoeken",
        "table3": "Overzicht onderzoeksaanvraag"
    };
    return mapping[tableId];
}

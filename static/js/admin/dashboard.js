document.addEventListener('DOMContentLoaded', function () {
    function setActiveTab(tabId) {
        localStorage.setItem("activeTab", tabId);
    }

    document.querySelectorAll('.title').forEach(tab => {
        tab.addEventListener('click', function () {
            setActiveTab(this.textContent.trim());
        });
    });


    const activeTab = localStorage.getItem("activeTab");
    if (activeTab) {
        const tabElement = [...document.querySelectorAll('.title')]
            .find(tab => tab.textContent.trim() === activeTab);
        if (tabElement) {
            tabElement.click();
        }
    }

    document.querySelectorAll('tbody').forEach(tbody => {
        tbody.addEventListener('click', function (event) {
            const target = event.target;
            const button = target.closest('.action-btn');
            if (!button) return;

            const action = button.getAttribute('data-action');
            const id = button.getAttribute('data-id');
            console.log("Clicked action:", action, "ID:", id);

            const activeTable = document.querySelector('.title.active')?.textContent.trim();
            if (!activeTable) {
                console.warn("Geen actieve tabel gevonden.");
                return;
            }

            if (activeTable === 'Gebruikers') {
                handleUserActions(action, id);
            } else if (activeTable === 'Nieuwe_Onderzoeken') {
                handleResearchActions(action, id);
            } else {
                console.warn("Onbekende tabel geselecteerd:", activeTable);
            }
        });
    });

    async function updateStatus(endpoint, id, status) {
        try {
            const response = await fetch(`/api/${endpoint}/${id}`, {
                method: "PATCH",
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ status }),
            });

            if (response.ok) {
                alert(`${endpoint} ${status.toLowerCase()}!`);


                const activeTable = document.querySelector('.title.active')?.textContent.trim();
                if (activeTable) {
                    setActiveTab(activeTable);
                }

                location.reload();
            } else {
                const errorData = await response.json();
                alert(`Fout bij bijwerken van ${endpoint}: ${errorData.message || "Onbekende fout."}`);
            }
        } catch (error) {
            console.error(`Fout bij bijwerken van ${endpoint}:`, error);
            alert("Er is een fout opgetreden.");
        }
    }

    function handleUserActions(action, id) {
        if (action === 'Details') {
            window.location.href = `/admin/user-detail?id=${id}`;
        } else if (action === 'Goedgekeurd' || action === 'Afgekeurd') {
            updateStatus('users', id, action);
        } else {
            console.warn("Onbekende gebruikersactie:", action);
        }
    }

    function handleResearchActions(action, id) {
        if (action === 'Details') {
            window.location.href = `/admin/research-detail?id=${id}`;
        } else if (action === 'Goedkeuren' || action === 'Afkeuren') {
            updateStatus('researches', id, action === 'Goedkeuren' ? 'Goedgekeurd' : 'Afgekeurd');
        } else {
            console.warn("Onbekende onderzoeksactie:", action);
        }
    }
});

document.addEventListener('DOMContentLoaded', function () {
    const actions = new Set(['Goedkeuren', 'Afkeuren']);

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

    const tbody = document.querySelector('.table-section');
    tbody.addEventListener('click', function (event) {
        const target = event.target;
        const button = target.closest('.action-btn');
        if (!button) return;

        const action = button.getAttribute('data-action');
        const id = button.getAttribute('data-id');

        const activeTable = document.querySelector('.title.active')?.textContent.trim();
        
        if (!activeTable) return;

        if (activeTable === 'Gebruikers') {
            handleUserActions(action, id);
        } else if (activeTable === 'Organisaties') {
            handleOrganizationActions(action, id);
        } else if (activeTable === 'Onderzoeken') {
            handleResearchActions(action, id);
        } else if (activeTable === 'Aanmeldingen') {
            handleSubscriptionActions(action, id);
        };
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
        } else if (actions.has(action)) {
            updateStatus('users', id, action);
        }
    }

    function handleOrganizationActions(action, id) {
        if (action === 'Details') {
            window.location.href = `/admin/organization-detail?id=${id}`;
        } else if (actions.has(action)) {
            updateStatus('organizations', id, action);
        }
    }

    function handleResearchActions(action, id) {
        if (action === 'Details') {
            window.location.href = `/admin/research-detail?id=${id}`;
        } else if (actions.has(action)) {
            updateStatus('researches', id, action);
        }
    }

    function handleSubscriptionActions(action, id) {
        if (action === 'Details') {
            window.location.href = `/admin/subscription_details?id=${id}`;
        } else if (actions.has(action)) {
            updateStatus('subscriptions', id, action);
        }
    }
});

import { showToast } from '../util/utils.js';

document.addEventListener('DOMContentLoaded', function () {
    const actions = new Map([
        ['Goedkeuren', 'Goedgekeurd'],
        ['Afkeuren', 'Afgekeurd']
    ]);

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
        const row = button.closest('tr');

        const activeTable = document.querySelector('.title.active')?.textContent.trim();

        if (!activeTable) return;

        if (activeTable === 'Gebruikers') {
            handleUserActions(action, id, row);
        } else if (activeTable === 'Organisaties') {
            handleOrganizationActions(action, id, row);
        } else if (activeTable === 'Onderzoeken') {
            handleResearchActions(action, id, row);
        } else if (activeTable === 'Aanmeldingen') {
            handleSubscriptionActions(action, id, row);
        }
    });

    async function updateStatus(endpoint, id, status, row) {
        try {
            const response = await fetch(`/api/${endpoint}/${id}`, {
                method: "PATCH",
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ status: actions.get(status) || status }),
            });

            if (response.ok) {
                window.dispatchEvent(new Event('table-refresh'));
                showToast('success', `${endpoint} is ${actions.get(status) || status}`);
            } else {
                showToast('error', `Fout bij het bijwerken van ${endpoint}`);
            }
        } catch (error) {
            console.error(`Fout bij bijwerken van ${endpoint}:`, error);
            showToast('error', `Er is een fout opgetreden bij het verwerken van de actie.`);
        }
    }

    function handleUserActions(action, id, row) {
        if (action === 'Details') {
            window.location.href = `/admin/user-detail?id=${id}`;
        } else if (actions.has(action)) {
            updateStatus('users', id, action, row);
        }
    }

    function handleOrganizationActions(action, id, row) {
        if (action === 'Details') {
            window.location.href = `/admin/organization-detail?id=${id}`;
        } else if (actions.has(action)) {
            updateStatus('organizations', id, action, row);
        }
    }

    function handleResearchActions(action, id, row) {
        if (action === 'Details') {
            window.location.href = `/admin/research-detail?id=${id}`;
        } else if (actions.has(action)) {
            updateStatus('researches', id, action, row);
        }
    }

    function handleSubscriptionActions(action, id, row) {
        if (action === 'Details') {
            window.location.href = `/admin/subscription_details?id=${id}`;
        } else if (actions.has(action)) {
            updateStatus('subscriptions', id, action, row);
        }
    }
});
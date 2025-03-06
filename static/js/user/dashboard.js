import { showToast } from '../util/utils.js';

document.addEventListener('DOMContentLoaded', function () {
    document.querySelectorAll('tbody').forEach(tbody =>
        tbody.addEventListener('click', function (event) {
        const target = event.target;
        const button = target.closest('.action-btn');

        if (!button) return;

        const action = button.getAttribute('data-action');
        const id = button.getAttribute('data-id');

        if (action === 'Informatie') {
            window.location.href = `/api/researches/${id}`;
        }

        if (action === 'Inschrijven') {
            target.disabled = true;
            handleJoinResearch(target, id); 
        }

        if (action === 'Uitschrijven') {
            target.disabled = true;
            handleWithdrawFromResearch(target, id); 
        }

    }));

    // handle user research join
    function handleJoinResearch(target, id) {
        fetch(`/api/researches/${id}/join`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
        })
            .then(response => response.json())
            .then(data => {
                const row = target.closest('tr');
                if (data.success && row) {
                    row.remove();
                    showToast('success', `${data.message}`);
                }
            })
            .catch(error => {
                showToast('error', 'Er is iets fout gegaan bij het inschrijven');
                console.error('Fetch error:', error);
            });
    }

    function handleWithdrawFromResearch(target, id) {
        fetch(`/api/researches/${id}/withdraw`, {
            method: 'DELETE',
            headers: {
                'Content-Type': 'application/json',
            },
        })
            .then(response => response.json())
            .then(data => {
                const row = target.closest('tr');
                if (data.success && row) {
                    row.remove();
                    console.log('TEST', data);
                    showToast('success', `${data.message}`);
                }
            })
            .catch(error => {
                showToast('error', 'Er is iets fout gegaan bij het uitschrijven');
                console.error('Fetch error:', error);
            });
    }

    // handle filter submit
    function filterHandler(filter) {
        filter.preventDefault();
        console.log('TEST', filter);
    }

    document.querySelectorAll('.filter-btn').forEach(button => {
        button.addEventListener('click', filterHandler);
    });
});
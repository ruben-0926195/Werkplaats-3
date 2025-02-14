document.addEventListener("DOMContentLoaded", function () {
    const tableBody = document.querySelector('#research-table tbody');
    let currentColumn = '';
    let currentOrder = '';

    function fetchData(sortColumn = '', sortOrder = 'asc') {
        fetch(`/api/researches/?sorteer_op=${sortColumn}&volgorde=${sortOrder}`)
            .then(response => response.json())
            .then(data => {
                if (!data.data || data.data.length === 0)
                    renderEmptyTable();
                else
                    renderTableRows(data.data);
            })
            .catch(error => {
                console.error('Error fetching data:', error);
                renderErrorRow();
            });
    }

    function renderTableRows(rows) {
        tableBody.innerHTML = rows.map(row => `
            <tr>
                <td>${row.titel}</td>
                <td>${row.begindatum}</td>
                <td>${row.einddatum}</td>
                <td>${row.beloning}</td>
                <td>${row.onderzoek_type}</td>
            </tr>
        `).join('');
    }

    function renderEmptyTable() {
        tableBody.innerHTML = `
            <tr>
                <td class="text-center py-5" colspan="6">
                    <i class="fa-solid fa-folder-open pb-2" aria-hidden="true"></i>
                    <p>Geen passende onderzoeken gevonden</p>
                </td>
            </tr>`;
    }

    function renderErrorRow() {
        tableBody.innerHTML = `
            <tr>
                <td class="text-center py-5" colspan="6">
                    <i class="fa-solid fa-exclamation-circle pb-2" aria-hidden="true"></i>
                    <p>Er is iets fout gegaan bij het ophalen van de onderzoeken</p>
                </td>
            </tr>`;
    }

    function handleSortingChange(column) {
        currentColumn = column.dataset.column;
        currentOrder = column.dataset.order = column.dataset.order === 'asc' ? 'desc' : 'asc';
        fetchData(currentColumn, currentOrder);
        handleSortingArrow(column, currentOrder);
    }

    function handleSortingArrow(column, order) {
        // hide all arrows and reset aria-sort
        document.querySelectorAll('.sortable').forEach(column => {
            column.querySelector('.fa-sort-up').classList.add('d-none');
            column.querySelector('.fa-sort-down').classList.add('d-none');
            column.setAttribute('aria-sort', 'none');
        });
        
        // show correct oarrow on clicked column and set aria-sort
        column.querySelector('.fa-sort-' + (order === 'desc' ? 'up' : 'down')).classList.remove('d-none');
        column.setAttribute('aria-sort', order);
    }

    fetchData();
    
    document.querySelectorAll('.sortable').forEach(column => {
        column.addEventListener('click', () => handleSortingChange(column));
    });

    setInterval(() => fetchData(currentColumn, currentOrder), 5000);
});
document.addEventListener("DOMContentLoaded", function () {
    const tableBody = document.querySelector('#onderzoeken-table tbody');
    const searchInput = document.querySelector('#search-input');
    let currentColumn = '';
    let currentOrder = '';
    let searchValue = '';

    function fetchData(sortColumn = '', sortOrder = 'asc', search = '') {
        fetch(`/api/researches/?sorteer_op=${sortColumn}&volgorde=${sortOrder}&zoekterm=${search}`)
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
            column.querySelector('.fa-sort').classList.remove('d-none');
            column.setAttribute('aria-sort', 'none');
        });
        
        // show correct arrow on clicked column and set aria-sort
        column.querySelector('.fa-sort-' + (order === 'desc' ? 'up' : 'down')).classList.remove('d-none');
        column.querySelector('.fa-sort').classList.add('d-none');
        column.setAttribute('aria-sort', order);
    }

    document.querySelectorAll('.sortable').forEach(column => {
        column.setAttribute('aria-sort', 'none');
        column.innerHTML += '<i class="fa-solid fa-sort-up ps-2 d-none"></i><i class="fa-solid fa-sort-down ps-2 d-none"></i><i class="fa-solid fa-sort ps-2"></i>';
        column.addEventListener('click', () => handleSortingChange(column));
    });
 
    // document.querySelector('#search-input').addEventListener('input', event => {
    //     searchValue = event.target.value;
    //     fetchData(currentColumn, currentOrder, searchValue);
    // });

    if (searchInput) {
        searchInput.addEventListener('input', event => {
            searchValue = event.target.value;
            fetchData(currentColumn, currentOrder, searchValue);
        });
    }

    fetchData();
    setInterval(() => fetchData(currentColumn, currentOrder, searchValue), 5000);
});
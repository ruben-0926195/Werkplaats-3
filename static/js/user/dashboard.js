document.addEventListener("DOMContentLoaded", function () {
    const tableBody = document.querySelector('#research-table tbody');

    function fetchData(sortColumn = '', sortOrder = 'asc') {
        console.log('Fetching data...', {sortColumn, sortOrder});

        fetch(`/api/researches/?sorteer_op=${sortColumn}&volgorde=${sortOrder}`)
            .then(response => response.json())
            .then(data => {
                if (!data.data || data.data.length === 0) {
                    tableBody.innerHTML = `
                    <tr class="empty-table-row" hidden>
                        <td class="text-center py-5" colspan="6">
                            <i class="fa-solid fa-folder-open pb-2" aria-hidden="true"></i>
                            <p>Geen passende onderzoeken gevonden</p>
                        </td>
                    </tr>`;
                    return;
                }

                let rows = data.data.map(row => `
                <tr>
                    <td>${row.titel}</td>
                    <td>${row.begindatum}</td>
                    <td>${row.einddatum}</td>
                    <td>${row.beloning}</td>
                    <td>${row.onderzoek_type}</td>
                </tr>
            `).join('');

                tableBody.innerHTML = rows;
            })
            .catch(error => console.error('Error fetching data:', error));
    }

    function handleSortingChange(column) {
        const columnName = column.dataset.column;
        const order = column.dataset.order;
        fetchData(columnName, order);
    }

    fetchData();

    document.querySelectorAll('.sortable').forEach(column => {
        column.addEventListener('click', () => handleSortingChange(column));
    });

    setInterval(() => fetchData(), 60000);
});
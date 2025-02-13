document.addEventListener("DOMContentLoaded", function () {
    const tableBody = document.querySelector("#research-table tbody");
    const emptyTableRow = document.querySelector(".empty-table-row");

    const visibleColumns = ["titel", "beperking", 'locatie', "begindatum", "einddatum", "onderzoek_type", "beloning"];

    function fetchData() {
        fetch("/api/researches/")
            .then(response => response.json())
            .then(json => {
                if (json.success) {
                    if (json.data.length > 0) {
                        renderTableRows(json.data);
                    } else {
                        toggleEmptyTableRow(true);
                    }
                } else {
                    toggleEmptyTableRow(true);
                    console.error("Error fetching table data:", json.message);
                }
            })
            .catch(error => {
                console.error("Error fetching table data:", error);
            });
    }

    function renderTableRows(data) {
        tableBody.innerHTML = "";
        data.forEach(row => {
            const rowElement = document.createElement("tr");

            visibleColumns.forEach((column) => {
                if (row.hasOwnProperty(column)) {
                    const cellElement = document.createElement("td");
                    cellElement.textContent = row[column];
                    rowElement.appendChild(cellElement);
                }
            });

            console.log('row', row);
            const actionsCell = document.createElement("td");
            actionsCell.innerHTML = `
                <a href="/onderzoek/${row["onderzoek_id"]}" class="btn btn-primary">Bekijk</a>
            `;
            rowElement.appendChild(actionsCell);

            tableBody.appendChild(rowElement);
        });
    }

    function toggleEmptyTableRow(show) {
        emptyTableRow.toggleAttribute("hidden", !show);
    }

    fetchData();
});

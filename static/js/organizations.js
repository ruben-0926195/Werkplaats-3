document.addEventListener("DOMContentLoaded", function () {
    fetch("/api/researches/?searchterm=")
        .then(response => response.json())
        .then(data => {
            let researches = data.data;
            let tbody = document.getElementById("onderzoeken-tbody");
            tbody.innerHTML = "";

            if (!Array.isArray(researches)) {
                researches = [researches];
            }

            researches.forEach(function (research) {
                let statusBadge;
                if (research.status === "Goedgekeurd") {
                    statusBadge = '<span class="badge bg-success">' + research.status + '</span>';
                } else if (research.status === "Nieuw") {
                    statusBadge = '<span class="badge bg-warning text-dark">' + research.status + '</span>';
                } else {
                    statusBadge = '<span class="badge bg-secondary">' + research.status + '</span>';
                }

                let row = document.createElement("tr");
                row.innerHTML = `
                    <td>${research.onderzoek_id}</td>
                    <td>${research.titel}</td>
                    <td>${research.begindatum}</td>
                    <td>${research.einddatum}</td>
                    <td>${research.beperking}</td>
                    <td>${research.onderzoek_type}</td>
                    <td>${research.beloning}</td>
                    <td>${statusBadge}</td>
                    <td>
                        <div class="d-flex gap-2">
                            <button class="btn btn-primary btn-sm update-btn" data-id="${research.onderzoek_id}">
                                <i class="fas fa-edit"></i>
                            </button>
                            <button class="btn btn-danger btn-sm delete-btn" data-id="${research.onderzoek_id}">
                                <i class="fas fa-trash-alt"></i>
                            </button>
                        </div>
                    </td>
                `;
                tbody.appendChild(row);
            });
        })
        .catch(error => console.error("Error:", error));
});

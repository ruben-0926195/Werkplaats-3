function getCookie(name) {
    const value = `; ${document.cookie}`;
    const parts = value.split(`; ${name}=`);
    if (parts.length === 2) return parts.pop().split(';').shift();
}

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

                const updateButton = row.querySelector('.update-btn');
                updateButton.addEventListener("click", function () {
                    const researchId = updateButton.getAttribute('data-id');
                    window.location.href = `/organisatie/bewerk/${researchId}`;
                });

                const deleteButton = row.querySelector('.delete-btn');
                deleteButton.addEventListener("click", function () {
                    const id = deleteButton.getAttribute('data-id');

                    fetch(`/api/researches/${id}`, {
                        method: "DELETE",
                        headers: {
                            "Content-Type": "application/json",
                            'X-CSRF-TOKEN': getCookie('csrf_access_token')
                        },
                    })
                        .then(response => response.json())
                        .then(data => {
                            console.log("Success:", data);
                            deleteButton.closest('tr').remove();
                        })
                        .catch(error => {
                            console.error("Fetch error:", error);
                        });
                });
            });
        })
        .catch(error => console.error("Error:", error));
});

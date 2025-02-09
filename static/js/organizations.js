$(document).ready(function () {
    $.ajax({
        url: "/api/researches/",
        type: "GET",
        data: {
            searchterm: ""
        },
        success: function (response) {
            var researches = response.data;
            var tbody = $('#onderzoeken-tbody');
            tbody.empty();

            if (!Array.isArray(researches)) {
                researches = [researches];
            }

            researches.forEach(function (research) {
                var statusBadge;
                if (research.status === "Goedgekeurd") {
                    statusBadge = '<span class="badge bg-success">' + research.status + '</span>';
                } else if (research.status === "Nieuw") {
                    statusBadge = '<span class="badge bg-warning text-dark">' + research.status + '</span>';
                } else {
                    statusBadge = '<span class="badge bg-secondary">' + research.status + '</span>';
                }

                var row = '<tr>' +
                    '<td>' + research.onderzoek_id + '</td>' +
                    '<td>' + research.titel + '</td>' +
                    '<td>' + research.begindatum + '</td>' +
                    '<td>' + research.einddatum + '</td>' +
                    '<td>' + research.beperking + '</td>' +
                    '<td>' + research.onderzoek_type + '</td>' +
                    '<td>' + research.beloning + '</td>' +
                    '<td>' + statusBadge + '</td>' +
                    '</tr>';
                tbody.append(row);
            });
        },
        error: function (xhr, status, error) {
            console.error("Error:", xhr.responseText);
        }
    });
});
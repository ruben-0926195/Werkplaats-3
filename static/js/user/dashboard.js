// TODO:
// - link buttons to right page or actions or modal? TBD

function getCookie(name) {
    const value = `; ${document.cookie}`;
    const parts = value.split(`; ${name}=`);
    if (parts.length === 2) return parts.pop().split(';').shift();
}

document.addEventListener("DOMContentLoaded", function () {

    function init() {
        addActionListeners();
        addFilterListeners();
    }

    // add event listeners to action buttons in tables
    function addActionListeners() {
        document.querySelectorAll('.action-btn').forEach(button =>
            button.addEventListener('click', ({ target }) =>
                actionHandler(target, target.dataset.action, target.dataset.id)
            )
        );
    }

    // handle action button clicks
    function actionHandler(target, action, id) {
        console.log(`${action} ${id}`);

        if (action === 'Informatie') {
            window.location.href = `/api/researches/${id}`;
        }

        if (action === 'Inschrijven') {
            target.disabled = true;
            handleJoinResearch(id); 
        }
    }

    // handle user research join
    function handleJoinResearch(id) {
        fetch(`/api/researches/${id}/join`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                'X-CSRF-TOKEN': getCookie('csrf_access_token')
            },
        })
            .then(response => response.json())
            .then(data => {
                console.log("Success:", data);
            })
            .catch(error => {
                console.error("Fetch error:", error);
            });
    }

    // add event listeners to filter forms
    function addFilterListeners() {
        document.querySelectorAll('.filter-form').forEach(form =>
            form.addEventListener('submit', filterHandler)
        );
    }

    // handle filter button clicks
    function filterHandler(filter) {
        filter.preventDefault();
        console.log('TEST', filter);
    }

    // initialize on each table refresh
    window.addEventListener('table-refresh', init);
});
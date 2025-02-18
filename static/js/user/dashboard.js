// TODO:
// - link buttons to right page or actions or modal? TBD

document.addEventListener("DOMContentLoaded", function () {

    function init() {
        addActionListeners();
        addFilterListeners();
    }

    // add event listeners to action buttons in tables
    function addActionListeners() {
        document.querySelectorAll('.action-btn').forEach(button =>
            button.addEventListener('click', ({ target }) =>
                actionHandler(target.dataset.action, target.dataset.id)
            )
        );
    }

    // handle action button clicks
    function actionHandler(action, id) {
        console.log(`${action} ${id}`);

        if (action === 'Informatie') {
            window.location.href = `/api/researches/${id}`;
        }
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
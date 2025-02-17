document.addEventListener("DOMContentLoaded", function () {
    function init() {
        addEventListeners();
    }

    // add event listeners to action buttons
    function addEventListeners() {
        document.querySelectorAll('.action-btn').forEach(button =>
            button.addEventListener('click', ({ target }) =>
                actionHandler(target.dataset.action, target.dataset.id)
            )
        );
    }

    // handle action button clicks
    function actionHandler(action, id) {
        console.log(`Action: ${action}, ID: ${id}`);
    }

    // initialize on each table refresh
    window.addEventListener('table-refresh', init);
});
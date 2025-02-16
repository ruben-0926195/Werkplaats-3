// TODO:
// - Table class
// - dynamic table data
// - dynamic sorting
// - dynamic search
// - dynamic filters
// - dynamic table pagination
// - dynamic table row actions
// - dynamic view click row event

class Table {
    constructor(tableSection) {
        
    }

    init() {
        
    }

    fetchData(sortColumn = '', sortOrder = 'asc', search = '') {
        
    }

    renderTableRows(rows) {
        
    }

    renderEmptyTable() {
    
    }

    renderErrorTable() {
    
    }

    handleSortingChange(column) {
    
    }

    handleSearchChange() {
        
    }
}

document.addEventListener("DOMContentLoaded", function () {
    const tableSections = document.querySelectorAll('.table-section');
    tableSections.forEach(tableSection => {
        new Table(tableSection);
    });
});
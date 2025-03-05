// TODO:
// - dynamic filters
// - dynamic table pagination

class Table {
    constructor(tableSection) {
        this.table = tableSection.querySelector('table');
        this.tableHeader = tableSection.querySelector('thead');
        this.tableBody = tableSection.querySelector('tbody');
        this.sortableColumns = tableSection.querySelectorAll('.sortable');
        this.searchInput = tableSection.querySelector('.search-input');

        this.apiEndpoint = tableSection.dataset.endpoint;
        this.linkEndpoint = tableSection.dataset.link;
        this.params = tableSection.dataset.params;
        this.placeholder = tableSection.dataset.placeholder;
        this.actions = JSON.parse(tableSection.dataset.actions || '[]');
        this.columnKeys = this.getColumnKeys();
        this.colSpan = this.columnKeys.length + (this.actions.length || 0);

        this.searchValue = this?.searchInput?.value || '';
        this.currentColumn = '';
        this.currentOrder = '';
        this.delay = Math.max(1000, parseInt(tableSection.dataset.delay));

        this.page = 1;
        this.records = 10;
        this.totalPages = 1;

        this.init();
    }

    init() {
        this.fetchData();
        this.searchInput?.addEventListener('input', () => this.handleSearchChange());
        this.sortableColumns?.forEach(column => {
            column.addEventListener('click', () => this.handleSortingChange(column));
            column.addEventListener('keypress', (event) => {
                if (event.key === 'Enter') {
                    this.handleSortingChange(column);
                }
            });
        });

        this.addPaginationControls();

        setInterval(() => {
            this.fetchData();
        }, this.delay);
    }

    fetchData() {
        const searchTermEncoded = encodeURIComponent(this.searchValue);
        const url = `/api/${this.apiEndpoint}/?sorteer_op=${this.currentColumn}&volgorde=${this.currentOrder}&zoekterm=${searchTermEncoded}&pagina=${this.page}&aantal=${this.records}${this.params || ''}`;

        fetch(url)
            .then(response => response.json())
            .then(data => {
                if (!data.data || data.data.length === 0) {
                    this.renderEmptyTable();
                } else {
                    this.renderTableRows(data.data);
                    this.updatePagination(data.total_pages, data.current_page);
                    window.dispatchEvent(new Event('table-refresh'));
                }
            })
            .catch(error => {
                console.error('Error fetching data:', error);
                this.renderErrorTable();
            });
    }

    renderTableRows(rows) {
        this.tableBody.innerHTML = rows.map(row => {
            return `
            <tr>
                ${this.columnKeys.map(column => `<td>${row[column]}</td>`).join('')}
                ${this.actions.length ? `<td class="text-nowrap">${this.renderActionButtons(row)}</td>` : ''}
            </tr>
        `;
        }).join('');
    }

    renderActionButtons(row) {
        return this.actions.map(action => {
            if (action.role === 'button') {
                return `
                    <button 
                        class="btn ${action.class} action-btn" 
                        data-action="${action.label}" 
                        data-id="${row[action.key]}">
                        <i class="${action.icon}"></i> ${action.label}
                    </button>
                `;
            } else if (action.role === 'link') {
                return `
                    <a 
                        href="/${this.linkEndpoint}/${row[action.key]}" 
                        class="btn ${action.class} action-btn">
                        <i class="${action.icon}"></i> ${action.label}
                    </a>
                `;
            }
        }).join('');
    }

    renderEmptyTable() {
        this.tableBody.innerHTML = `
        <tr aria-live="polite">
            <td class="text-center py-5" colspan="${this.colSpan}">
                <i class="fa-solid fa-folder-open pb-2" aria-hidden="true"></i>
                <p class="no-results-message" role="alert" >Geen passende ${this.placeholder} gevonden</p>
            </td>
        </tr>`;
    }

    renderErrorTable() {
        this.tableBody.innerHTML = `
            <tr aria-live="polite">
                <td class="text-center py-5" colspan="${this.colSpan}">
                    <i class="fa-solid fa-exclamation-circle pb-2" aria-hidden="true"></i>
                    <p class="error-message" role="alert" >Er is iets fout gegaan bij het ophalen van de ${this.placeholder}</p>
                </td>
            </tr>`;
    }

    handleSortingChange(column) {
        this.currentColumn = column.dataset.column;
        this.currentOrder = column.dataset.order = column.dataset.order === 'asc' ? 'desc' : 'asc';
        this.fetchData();

        // reset all columns orders
        this.sortableColumns.forEach(column => {
            column.setAttribute('data-order', 'none');
            column.setAttribute('aria-sort', 'none');
        });

        // set order current column
        let ariaSort = this.currentOrder === 'asc' ? 'ascending' : 'descending';
        column.setAttribute('aria-sort', ariaSort);
        column.setAttribute('data-order', this.currentOrder);
    }

    handleSearchChange() {
        this.searchValue = this.searchInput.value;
        this.fetchData();
    }

    getColumnKeys() {
        return Array.from(this.tableHeader.querySelectorAll('[data-column]')).map(column => column.dataset.column);
    }

    addPaginationControls() {
        const prevButton = document.querySelector('.prev-page');
        const nextButton = document.querySelector('.next-page');

        nextButton.addEventListener('click', () => {
            if (this.page < this.totalPages) {
                this.page++;
                this.fetchData();
            }
        });

        prevButton.addEventListener('click', () => {
            if (this.page > 1) {
                this.page--;
                this.fetchData();
            }
        });
    }

    updatePagination(totalPages, currentPage) {
        this.totalPages = totalPages;
        this.page = currentPage;

        document.getElementById('current-page').textContent = this.page;
        document.getElementById('total-pages').textContent = this.totalPages;

        const prevButton = document.querySelector('.prev-page');
        const nextButton = document.querySelector('.next-page');

        prevButton.disabled = this.page <= 1;
        nextButton.disabled = this.page >= this.totalPages;
    }
}

document.addEventListener('DOMContentLoaded', () => {
    const tableSection = document.querySelector('.table-section');
    if (tableSection) {
        new Table(tableSection);
    }
});
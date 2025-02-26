const form = document.getElementById('accessibility-form');
const themeSelect = document.getElementById('theme-select');

form.addEventListener('submit', event => {
    event.preventDefault();
    const selectedOption = themeSelect.options[themeSelect.selectedIndex];
    const themeName = selectedOption.value;
    const colors = selectedOption.dataset.colors ? JSON.parse(selectedOption.dataset.colors) : null;

    if (colors) {
        document.body.setAttribute('data-bs-theme', themeName);

        Object.entries(colors).forEach(([key, value]) => {
            document.documentElement.style.setProperty(`--${key.replace(/_/g, '-')}`, value);
        });
    }
});

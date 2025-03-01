import { setCookie, getCookie } from '../util/utils.js';

document.addEventListener('DOMContentLoaded', function () {
    const accessibilityForm = document.getElementById('accessibility-form');
    const themeSelect = document.getElementById('theme-select');
    const colorInputs = document.querySelectorAll('input[type="color"]');

    function applyTheme(theme) {
        document.body.className = `${theme}-theme`;
        document.body.setAttribute('data-bs-theme', theme);

        if (theme === 'custom') {
            applyCustomColors();
        }
    }

    function applyCustomColors() {
        const savedColors = getCookie('custom-colors');
        if (savedColors) {
            const colors = JSON.parse(savedColors);
            for (const [key, value] of Object.entries(colors)) {
                document.body.style.setProperty(`--${key}`, value);
                document.getElementById(`${key}-color`).value = value;
            }
        }
    }

    function getCustomColors() {
        const colors = {};
        colorInputs.forEach(input => {
            colors[input.name] = input.value;
        });

        return colors;
    }
    
    function init() {
        const savedTheme = getCookie('theme') || 'light';
        themeSelect.value = savedTheme;
        applyTheme(savedTheme);
    }

    accessibilityForm.addEventListener('submit', function (event) {
        event.preventDefault();
        const theme = themeSelect.value;
        if (theme === 'custom')
            setCookie('custom-colors', JSON.stringify(getCustomColors()), 31);

        setCookie('theme', theme, 31);
        applyTheme(theme);
    });

    init();
});
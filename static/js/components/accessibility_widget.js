import { setCookie, getCookie } from '../util/utils.js';

document.addEventListener('DOMContentLoaded', function () {
    const accessibilityForm = document.getElementById('accessibility-form');
    const themeSelect = document.getElementById('theme-select');

    function applyTheme(theme) {
        const option = themeSelect.querySelector(`option[value='${theme}']`);
        if (option) {
            const colors = JSON.parse(option.dataset.colors);
            Object.keys(colors).forEach(key => {
                document.documentElement.style.setProperty(`--${key.replace(/_/g, '-')}`, colors[key]);
            });
            document.body.className = `${theme}-theme`;
            document.body.setAttribute('data-bs-theme', theme);
        }
    }

    const savedTheme = getCookie('selectedTheme');
    if (savedTheme) {
        themeSelect.value = savedTheme;
        applyTheme(savedTheme);
    }

    accessibilityForm.addEventListener("submit", function (event) {
        event.preventDefault();
        setCookie('selectedTheme', themeSelect.value, 31);
        applyTheme(themeSelect.value);
    });
});

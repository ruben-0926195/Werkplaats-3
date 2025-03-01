
// set the value of a form field
function setFieldValue(id, value='', type='text', name='') {
    const element = document.getElementById(id);
    if (element) {
        switch (type) {
            case 'radio':
                element.querySelectorAll('input[type="radio"]').forEach(el => {
                    el.checked = el.value === value;
                })
                break;
            case 'select':
                element.querySelectorAll('option').forEach(option => {
                    option.selected = value.includes(option.text);
                });
                break;
            case 'checkbox':
                value.split(', ').forEach(option => {
                    const input = document.querySelector(`input[name="${name}"][value="${option}"]`);
                    if (input) input.checked = true;
                });
                break;
            default:
                element.value = value;
        }
    }
}

function getCookie(name) {
    const value = `; ${document.cookie}`;
    const parts = value.split(`; ${name}=`);
    if (parts.length === 2) return parts.pop().split(';').shift();
}

function setCookie(name, value, days=31) {
    const date = new Date();
    date.setTime(date.getTime() + days * 24 * 60 * 60 * 1000);
    const expires = '; expires=' + date.toUTCString();
    document.cookie = name + '=' + value + '; path=/' + expires;
}

export { setFieldValue, setCookie, getCookie };
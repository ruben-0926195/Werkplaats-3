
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

// determine if a color is light or dark CREDITS (Andreas Wik August 7, 2018) https://awik.io/determine-color-bright-dark-using-javascript/
function isLightOrDark(color) {
    var r, g, b, hsp;
    
    color = +("0x" + color.slice(1).replace( 
    color.length < 5 && /./g, '$&$&'));

    r = color >> 16;
    g = color >> 8 & 255;
    b = color & 255;
    
    hsp = Math.sqrt(
        0.299 * (r * r) +
        0.587 * (g * g) +
        0.114 * (b * b)
    );

    if (hsp>127.5) 
        return 'light';
    return 'dark';
}

export { setFieldValue, setCookie, getCookie, isLightOrDark };
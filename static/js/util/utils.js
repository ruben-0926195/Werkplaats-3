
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

function showToast(type, message, delay=8000) {
    const toastContainer = document.querySelector('.toast-container');
    const icons = {
        info: 'fa-circle-info',
        danger: 'fa-circle-exclamation',
        success: 'fa-circle-check'
    };

    toastContainer.innerHTML = `
        <div class="toast toast-${type} show mt-2" role="alert" aria-live="assertive" data-bs-autohide="true" data-bs-dismiss data-bs-delay="${delay}">
            <div class="w-100 d-flex justify-content-between align-items-center">
                <div class="toast-body d-flex align-items-center">
                    <i class="toast-icon fa-solid ${icons[type]}" aria-hidden="true"></i>
                    <p class="toast-text m-0">${message}</p>
                </div>
                <button type="button" class="toastify-close-button btn-close ms-2 me-0" data-bs-dismiss="toast" aria-label="Verberg notificatie" title="Verberg notificatie"></button>
            </div>
            <div class="progress-bar" style="animation-duration: ${delay}ms;" aria-hidden="true"></div>
        </div>
    `;

    // shows up as error in pycharm (doesn't realize bootstrap is loaded but it's valid and working code) (https://getbootstrap.com/docs/5.0/components/toasts/)
    const bsToast = new bootstrap.Toast(toastContainer.lastElementChild);
    bsToast.show();
}

// determine if a color is light or dark CREDITS (Andreas Wik August 7, 2018) https://awik.io/determine-color-bright-dark-using-javascript/
function isLightOrDark(color) {
    let r, g, b, hsp;
    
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

export { setFieldValue, setCookie, getCookie, isLightOrDark, showToast };
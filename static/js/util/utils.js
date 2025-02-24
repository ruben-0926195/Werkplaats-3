
// set the value of a form field
function setFieldValue(id, value='') {
    const element = document.getElementById(id);
    if (element) {
        element.value = value;
    }
}

export { setFieldValue };
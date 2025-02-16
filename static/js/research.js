function getCookie(name) {
    const value = `; ${document.cookie}`;
    const parts = value.split(`; ${name}=`);
    if (parts.length === 2) return parts.pop().split(';').shift();
}

document.getElementById("research-form").addEventListener("submit", function(event) {
  event.preventDefault();

  const formData = new FormData(event.target);
  const data = Object.fromEntries(formData.entries());

  fetch("/api/researches/", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      'X-CSRF-TOKEN': getCookie('csrf_access_token')
    },
    body: JSON.stringify(data)
  })
  .then(response => {
    console.log("Response status:", response.status);
    return response.json();
  })
  .then(data => {
    console.log("Success:", data);
  })
  .catch(error => {
    console.error("Fetch error:", error);
  });
});

document.getElementById("research-form-update").addEventListener("submit", function(event) {
  event.preventDefault();

  const formData = new FormData(event.target);
  const data = Object.fromEntries(formData.entries());

  fetch("/api/researches/", {
    method: "PUT",
    headers: {
      "Content-Type": "application/json",
      'X-CSRF-TOKEN': getCookie('csrf_access_token')
    },
    body: JSON.stringify(data)
  })
  .then(response => {
    console.log("Response status:", response.status);
    return response.json();
  })
  .then(data => {
    console.log("Success:", data);
  })
  .catch(error => {
    console.error("Fetch error:", error);
  });
});


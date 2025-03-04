document.getElementById("research-form").addEventListener("submit", function(event) {
  event.preventDefault();

  const formData = new FormData(event.target);
  const data = Object.fromEntries(formData.entries());

  fetch("/api/researches/", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify(data)
  })
  .then(response => {
    console.log("Response status:", response.status);
    return response.json();
  })
  .then(data => {
    console.log("Success:", data);
    window.location.href = `/organisatie`
  })
  .catch(error => {
    console.error("Fetch error:", error);
  });
});

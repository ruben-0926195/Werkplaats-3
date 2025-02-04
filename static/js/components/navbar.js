(async () => {
    try {
        const response = await fetch("/components/navbar");
        if (!response.ok) {
            throw new Error(`HTTP error! Status: ${response.status}`);
        }
  
        const data = await response.json();
        const navbarContainer = document.getElementById("navbar");
        navbarContainer.innerHTML = "";
  
        data.forEach(item => {
            const navItem = document.createElement("li");
            navItem.className = "nav-item";
            let navLink;
  
            if (item[0] !== 'Logout') {
                navLink = document.createElement("a");
                navLink.href = item[1];
                navLink.textContent = item[0];
            } else {
                navLink = document.createElement("button");
                navLink.textContent = item[0];
                navLink.id = 'logout';
            }
          
            navLink.className = "nav-link text-white mx-3";
            navItem.appendChild(navLink);
            navbarContainer.appendChild(navItem);
        });
  
        const navLinks = document.querySelectorAll('.navbar-nav .nav-link');
        navLinks.forEach(link => {
            if (link.href === window.location.href) {
                link.classList.add('active');
                link.setAttribute('aria-current', 'page');
            }
        });
  
        const logoutButton = document.querySelector('#logout');
        if (logoutButton) {
            logoutButton.addEventListener('click', (event) => {
                event.preventDefault();
                logoutRequest();
            });
        }
  
    } catch (error) {
        console.error("Er ging iets mis bij het ophalen van de navigatie-elementen", error);
    }
  })();
  
  document.querySelector('#navbarSideCollapse').addEventListener('click', () => {
      document.querySelector('.offcanvas-collapse').classList.toggle('open')
  });
function showInfo(company) {
    alert(company + " is one of the top automobile companies in the world!");
}



function toggleDropdown(event) {
    event.preventDefault();
    const menu = event.target.nextElementSibling;
    menu.style.display = (menu.style.display === "block") ? "none" : "block";
}
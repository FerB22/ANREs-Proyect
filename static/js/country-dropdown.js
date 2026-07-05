document.addEventListener('DOMContentLoaded', function () {
    const dropdown = document.getElementById('countryDropdown');
    if (!dropdown) return;

    const toggleButton = dropdown.querySelector('.country-dropdown-toggle');
    const menu = dropdown.querySelector('.country-dropdown-menu');
    const label = dropdown.querySelector('#countryDropdownLabel');
    const hiddenInput = dropdown.querySelector('#countryDropdownInput');

    // Abrir/cerrar el menú
    toggleButton.addEventListener('click', function (event) {
        event.stopPropagation();
        dropdown.classList.toggle('open');
    });

    // Seleccionar un país
    menu.querySelectorAll('.country-dropdown-item').forEach(function (item) {
        item.addEventListener('click', function () {
            const value = item.getAttribute('data-value');
            const text = item.textContent.trim();

            hiddenInput.value = value;
            label.textContent = text;

            dropdown.classList.remove('open');
        });
    });

    // Cerrar si hago click fuera
    document.addEventListener('click', function (event) {
        if (!dropdown.contains(event.target)) {
            dropdown.classList.remove('open');
        }
    });
});
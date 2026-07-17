document.addEventListener("click", function (event) {
    const link = event.target.closest("[data-confirm]");
    if (!link) return;

    const message = link.getAttribute("data-confirm") || "Are you sure?";
    if (!window.confirm(message)) {
        event.preventDefault();
    }
});
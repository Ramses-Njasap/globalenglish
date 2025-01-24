let modalOpen = document.getElementById("modalOpen")
let modalClose = document.getElementById("modalClose")
let modal = document.getElementById("modal")
let tedVideoPresentation = document.getElementById("tedVideoPresentation")

modalOpen.addEventListener("click", () => {
    modal.style.display = "flex";
    disableScroll();
})

modalClose.addEventListener("click", () => {
    tedVideoPresentation.src = tedVideoPresentation.src
    modal.style.display = "none";
    enableScroll();
})

function disableScroll() {
    document.body.style.overflow = "hidden";
}

function enableScroll() {
    document.body.style.overflow = "auto"; // or document.body.style.overflow = "";
}

const slides = document.querySelectorAll(".hero-slides .hero-slide");

if (slides.length > 1) {
    const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
    let currentSlide = 0;
    let timer;

    function syncRotation() {
        clearInterval(timer);
        if (document.hidden || reducedMotion.matches) return;

        timer = setInterval(() => {
            slides[currentSlide].classList.remove("active");
            currentSlide = (currentSlide + 1) % slides.length;
            slides[currentSlide].classList.add("active");
        }, 10000);
    }

    document.addEventListener("visibilitychange", syncRotation);
    reducedMotion.addEventListener("change", syncRotation);
    syncRotation();
}

if ("IntersectionObserver" in window) {
    const revealItems = document.querySelectorAll("[data-reveal]");
    const revealObserver = new IntersectionObserver(function (entries) {
        for (const entry of entries) {
            if (entry.isIntersecting) {
                entry.target.classList.remove("reveal-pending");
                revealObserver.unobserve(entry.target);
            }
        }
    }, { threshold: 0.08 });

    for (const item of revealItems) {
        if (item.getBoundingClientRect().top >= window.innerHeight) {
            item.classList.add("reveal-pending");
            revealObserver.observe(item);
            item.addEventListener("focusin", function () {
                item.classList.remove("reveal-pending");
                revealObserver.unobserve(item);
            }, { once: true });
        }
    }
}

const menuToggle = document.getElementById("menu-toggle");
const navigation = document.getElementById("navigation");

if (menuToggle && navigation) {

    function closeMenu() {
        menuToggle.classList.remove("active");
        navigation.classList.remove("active");
        menuToggle.setAttribute("aria-expanded", "false");
        menuToggle.setAttribute("aria-label", "Открыть меню");
    }

    menuToggle.addEventListener("click", function () {

        const isOpen = navigation.classList.toggle("active");

        menuToggle.classList.toggle("active", isOpen);

        menuToggle.setAttribute("aria-expanded", String(isOpen));

        menuToggle.setAttribute(
            "aria-label",
            isOpen ? "Закрыть меню" : "Открыть меню"
        );

    });

    navigation.querySelectorAll("a").forEach(function (link) {

        link.addEventListener("click", closeMenu);

    });

    document.addEventListener("keydown", function (event) {
        if (event.key === "Escape" && navigation.classList.contains("active")) {
            closeMenu();
            menuToggle.focus();
        }
    });

}
const slides = document.querySelectorAll(".hero-slide");
const prevButton = document.getElementById("prev-slide");
const nextButton = document.getElementById("next-slide");
const pauseButton = document.getElementById("pause-slider");
const counter = document.getElementById("slide-counter");

if (slides.length > 0 && prevButton && nextButton && pauseButton && counter) {

    let currentSlide = 0;
    let timer = null;

    function showSlide(index) {
        slides[currentSlide].classList.remove("active");

        currentSlide = (index + slides.length) % slides.length;

        slides[currentSlide].classList.add("active");

        counter.textContent =
            String(currentSlide + 1).padStart(2, "0") +
            " / " +
            String(slides.length).padStart(2, "0");
    }

    nextButton.addEventListener("click", function () {
        showSlide(currentSlide + 1);
    });

    prevButton.addEventListener("click", function () {
        showSlide(currentSlide - 1);
    });

    function startSlider() {
        clearInterval(timer);

        timer = setInterval(function () {
            showSlide(currentSlide + 1);
        }, 5000);

        pauseButton.textContent = "Пауза";
    }

    function stopSlider() {
        clearInterval(timer);
        timer = null;
        pauseButton.textContent = "Старт";
    }

    pauseButton.addEventListener("click", function () {
        if (timer === null) {
            startSlider();
        } else {
            stopSlider();
        }
    });

    showSlide(0);

    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
        stopSlider();
    } else {
        startSlider();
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
        if (event.key === "Escape") {
            closeMenu();
        }
    });

}

/* ============================== */
/* PREMIUM WHITE HEADER V2        */
/* ============================== */

.header {
    background: #ffffff;
    color: var(--dark);
    padding: 10px 0;
    border-bottom: 3px solid var(--accent);
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.06);
}

/* Логотип */

.logo {
    background: transparent;
    padding: 0;
    border-radius: 0;
}

.logo img {
    width: 190px;
    height: auto;
    display: block;
}

/* Навигация */

.navigation {
    gap: 24px;
}

.navigation a {
    color: #252a31;
    font-size: 15px;
    font-weight: 600;
    white-space: nowrap;
}

.navigation a:hover {
    color: #9c7400;
}

.navigation a::after {
    background: var(--accent);
}

/* Кнопка звонка */

.header .button {
    border-radius: 8px;
    padding: 12px 24px;
    white-space: nowrap;
}

/* Мобильное меню */

.menu-toggle {
    border: 1px solid #dddddd;
    background: #f4f5f7;
}

.menu-toggle span {
    background: var(--dark);
}

@media (max-width: 1100px) {

    .logo img {
        width: 150px;
    }

    .navigation a {
        border-bottom: 1px solid #e5e7eb;
    }

    .navigation {
        gap: 0;
    }
}
const slides = document.querySelectorAll(".hero-slide");
const indicators = document.querySelectorAll(".slide-indicator"); // НОВОЕ: Точки-индикаторы
const prevButton = document.getElementById("prev-slide");
const nextButton = document.getElementById("next-slide");
const pauseButton = document.getElementById("pause-slider");
const counter = document.getElementById("slide-counter");
const caption = document.getElementById("slide-caption");
const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");

if (slides.length > 0 && prevButton && nextButton && pauseButton && counter) {

    let currentSlide = 0;
    let timer = null;

    function showSlide(index) {
        // Убираем активный класс у текущего слайда и текущей точки
        slides[currentSlide].classList.remove("active");
        if (indicators.length > 0) {
            indicators[currentSlide].classList.remove("active");
        }

        // Вычисляем новый индекс
        currentSlide = (index + slides.length) % slides.length;

        // Добавляем активный класс новому слайду и новой точке
        slides[currentSlide].classList.add("active");
        if (indicators.length > 0) {
            indicators[currentSlide].classList.add("active");
        }

        // Обновляем счетчик
        counter.textContent =
            String(currentSlide + 1).padStart(2, "0") +
            " / " +
            String(slides.length).padStart(2, "0");

        // Обновляем подпись
        if (caption) {
            caption.textContent = slides[currentSlide].dataset.caption;
        }
    }

    nextButton.addEventListener("click", function () {
        showSlide(currentSlide + 1);
        if (timer !== null) startSlider();
    });

    prevButton.addEventListener("click", function () {
        showSlide(currentSlide - 1);
        if (timer !== null) startSlider();
    });

    // НОВОЕ: Обработка кликов по точкам-индикаторам
    if (indicators.length > 0) {
        indicators.forEach(function(dot) {
            dot.addEventListener("click", function () {
                // Берем индекс из атрибута data-slide-to
                const targetIndex = parseInt(this.getAttribute("data-slide-to"));
                showSlide(targetIndex);
                // Перезапускаем таймер, если он работает
                if (timer !== null) startSlider();
            });
        });
    }

    function startSlider() {
        clearInterval(timer);

        timer = setInterval(function () {
            showSlide(currentSlide + 1);
        }, 6500);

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

    if (reducedMotion.matches) {
        stopSlider();
    } else {
        startSlider();
    }

    reducedMotion.addEventListener("change", function (event) {
        if (event.matches) stopSlider();
    });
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
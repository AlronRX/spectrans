const motion = matchMedia("(prefers-reduced-motion: reduce)");
const slides = document.querySelectorAll(".hero-slides img");

if (slides.length > 1) {
    let current = 0;
    let timer;
    let preload;

    function rotate() {
        clearTimeout(timer);
        clearTimeout(preload);
        if (document.hidden || motion.matches) return;
        const next = (current + 1) % slides.length;
        const image = slides[next];
        preload = setTimeout(() => {
            if (!image.src) {
                image.src = image.dataset.small && innerWidth <= 790
                    ? image.dataset.small : image.dataset.src;
            }
        }, 4000);
        timer = setTimeout(() => {
            if (image.complete && image.naturalWidth) {
                document.querySelector(".hero-slides .active").classList.remove("active");
                image.classList.add("active");
            }
            current = next;
            rotate();
        }, 10000);
    }

    motion.addEventListener("change", rotate);
    document.addEventListener("visibilitychange", rotate);
    rotate();
}

const toggle = document.querySelector(".menu-toggle");
const menu = document.getElementById("navigation");
function setMenu(open) {
    toggle.setAttribute("aria-expanded", String(open));
    toggle.setAttribute("aria-label", open ? "Закрыть меню" : "Открыть меню");
}
toggle.addEventListener("click", () => setMenu(toggle.getAttribute("aria-expanded") !== "true"));
document.addEventListener("click", event => {
    if (!toggle.contains(event.target)) setMenu(false);
});
document.addEventListener("focusin", event => {
    if (!menu.contains(event.target) && event.target !== toggle) setMenu(false);
});
document.addEventListener("keydown", event => {
    if (event.key === "Escape" && toggle.getAttribute("aria-expanded") === "true") {
        setMenu(false);
        toggle.focus();
    }
});
matchMedia("(max-width: 1120px)").addEventListener("change", () => setMenu(false));

function onApproach(selector, callback, margin = "0px") {
    const items = document.querySelectorAll(selector);
    if (!("IntersectionObserver" in window)) {
        items.forEach(callback);
        return;
    }
    const observer = new IntersectionObserver(entries => {
        for (const entry of entries) {
            if (!entry.isIntersecting) continue;
            observer.unobserve(entry.target);
            callback(entry.target);
        }
    }, { rootMargin: margin });
    items.forEach(item => observer.observe(item));
}

if (!motion.matches) onApproach("[data-reveal]", item => item.classList.add("enter"));
// Keep the address and an external route available while the widget is pending.
onApproach(".contact-map", map => {
    const cover = map.querySelector(".map-cover");
    const retry = cover.querySelector("button");
    const status = cover.querySelector(".map-status");
    const template = map.querySelector("iframe");
    template.remove();
    function loadMap() {
        retry.hidden = true;
        status.textContent = "Загружаем карту…";
        const frame = template.cloneNode();
        function unavailable() {
            frame.remove();
            status.textContent = "Карта временно недоступна";
            retry.hidden = false;
        }
        if (!navigator.onLine) return unavailable();
        const timer = setTimeout(unavailable, 12000);
        frame.addEventListener("load", () => {
            clearTimeout(timer);
            if (!frame.isConnected) return;
            cover.hidden = true;
            frame.removeAttribute("tabindex");
        }, { once: true });
        frame.src = frame.dataset.src;
        map.append(frame);
    }
    retry.addEventListener("click", loadMap);
    loadMap();
}, "300px");

document.querySelectorAll(".machine").forEach(card => {
    const dialog = card.querySelector("dialog");
    card.querySelector(".machine-photo").addEventListener("click", () => dialog.showModal());
    dialog.addEventListener("click", event => {
        if (event.target === dialog) dialog.close();
    });
});

const form = document.querySelector(".order-form");
if (form) {
    const phone = form.elements.phone;
    phone.addEventListener("input", event => {
        if (event.isComposing || event.inputType?.startsWith("delete")) return;
        const before = phone.value.slice(0, phone.selectionStart).replace(/\D/g, "").length;
        let digits = phone.value.replace(/\D/g, "");
        if (!digits) return;
        const prefix = phone.value.startsWith("+7") || (/^[78]/.test(digits) && digits.length !== 10);
        if (prefix) digits = digits.slice(1);
        digits = digits.slice(0, 10);
        let value = "+7";
        if (digits) value += " (" + digits.slice(0, 3);
        if (digits.length > 3) value += ") " + digits.slice(3, 6);
        if (digits.length > 6) value += "-" + digits.slice(6, 8);
        if (digits.length > 8) value += "-" + digits.slice(8);
        phone.value = value;
        let caret = 0, remaining = before + (prefix ? 0 : 1);
        while (remaining && caret < value.length) {
            if (/\d/.test(value[caret++])) remaining--;
        }
        phone.setSelectionRange(caret, caret);
    });
    const button = form.querySelector("button[type=submit]");
    const status = form.querySelector("[role=status]");
    const original = status.textContent;
    form.querySelector("[role=alert]")?.focus();
    form.addEventListener("submit", event => {
        if (button.disabled) return event.preventDefault();
        button.disabled = true;
        status.textContent = "Отправляем заявку…";
    });
    window.addEventListener("pageshow", () => {
        button.disabled = false;
        status.textContent = original;
    });
}

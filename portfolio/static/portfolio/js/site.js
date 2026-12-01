document.addEventListener("DOMContentLoaded", () => {
    const revealItems = document.querySelectorAll(".reveal");
    const nav = document.getElementById("mainNav");

    if ("IntersectionObserver" in window) {
        document.body.classList.add("reveal-ready");
        const observer = new IntersectionObserver((entries, currentObserver) => {
            entries.forEach((entry) => {
                if (entry.isIntersecting) {
                    entry.target.classList.add("is-visible");
                    currentObserver.unobserve(entry.target);
                }
            });
        }, { threshold: 0.12 });

        revealItems.forEach((item) => observer.observe(item));
    }

    if (nav && window.bootstrap) {
        nav.querySelectorAll("a[href^='#']").forEach((link) => {
            link.addEventListener("click", () => {
                if (window.matchMedia("(max-width: 991.98px)").matches) {
                    bootstrap.Collapse.getOrCreateInstance(nav).hide();
                }
            });
        });
    }
});

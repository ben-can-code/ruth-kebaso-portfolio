document.addEventListener("DOMContentLoaded", () => {

    // ── Scroll reveal ──────────────────────────────────────────────
    const revealItems = document.querySelectorAll(".reveal");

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

    // ── Mobile nav: close menu when any anchor link is tapped ──────
    const navEl = document.getElementById("mainNav");

    if (navEl && window.bootstrap) {
        const collapse = bootstrap.Collapse.getOrCreateInstance(navEl, { toggle: false });

        // Close on any nav anchor link click
        navEl.querySelectorAll("a[href^='#']").forEach((link) => {
            link.addEventListener("click", () => {
                if (window.matchMedia("(max-width: 991.98px)").matches) {
                    collapse.hide();
                }
            });
        });

        // Close when tapping outside the navbar on mobile
        document.addEventListener("click", (e) => {
            if (
                window.matchMedia("(max-width: 991.98px)").matches &&
                navEl.classList.contains("show") &&
                !navEl.contains(e.target) &&
                !e.target.closest(".navbar-toggler")
            ) {
                collapse.hide();
            }
        });
    }

    // ── Active nav link highlight on scroll ───────────────────────
    const sections = document.querySelectorAll("section[id]");
    const navLinks = document.querySelectorAll(".site-nav .nav-link[href^='#']");

    if (sections.length && navLinks.length) {
        const activateLink = () => {
            let current = "";
            sections.forEach((section) => {
                const sectionTop = section.offsetTop - 100;
                if (window.scrollY >= sectionTop) {
                    current = section.getAttribute("id");
                }
            });

            navLinks.forEach((link) => {
                link.classList.remove("active");
                if (link.getAttribute("href") === `#${current}`) {
                    link.classList.add("active");
                }
            });
        };

        window.addEventListener("scroll", activateLink, { passive: true });
        activateLink();
    }

});

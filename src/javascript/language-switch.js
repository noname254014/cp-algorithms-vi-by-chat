(() => {
    const isVietnamese = /^\/vi(?:\/|$)/.test(window.location.pathname);

    document.querySelectorAll("[data-cp-language]").forEach((link) => {
        const language = link.dataset.cpLanguage;
        const target = new URL(window.location.href);

        if (language === "vi" && !isVietnamese) {
            target.pathname = `/vi${target.pathname}`;
        } else if (language === "en" && isVietnamese) {
            target.pathname = target.pathname.replace(/^\/vi(?=\/|$)/, "") || "/";
        }

        link.href = target.href;
        if ((language === "vi") === isVietnamese) {
            link.setAttribute("aria-current", "page");
        }
    });
})();

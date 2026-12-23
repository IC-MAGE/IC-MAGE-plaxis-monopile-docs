(() => {
  // Use the same heading IDs and example links on Pages and in the extracted guide.
  const article = document.querySelector("main");
  const panel = document.querySelector(".section-nav");
  const details = panel.querySelector("details");
  const example = article.querySelector('a[href$=".xlsx"], a[href$=".ipynb"]');
  if (example) {
    const link = example.cloneNode(true);
    link.className = "example";
    document.querySelector(".tutorial-nav").append(link);
  }

  let chapter;
  const sections = Array.from(article.querySelectorAll("h2[id], h3[id]"), heading => {
    if (heading.matches("h2")) chapter = heading;
    const link = document.createElement("a");
    link.href = "#" + heading.id;
    link.textContent = heading.textContent;
    if (heading !== chapter) link.className = "subsection";
    heading.tabIndex = -1;
    details.append(link);
    return {heading, link, chapter};
  });

  const wide = matchMedia("(min-width: 68rem)");
  // On the long Excel page, expand only the current worksheet's subheadings.
  const longList = article.querySelectorAll("h2").length > 12;
  let current;

  function syncSections() {
    const atEnd = window.scrollY + window.innerHeight >= document.documentElement.scrollHeight - 2;
    const active = atEnd ? sections.at(-1)
      : sections.findLast(item => item.heading.getBoundingClientRect().top <= 54);
    if (current === active) return;
    current = active;
    for (const {heading, link, chapter} of sections) {
      if (heading === active?.heading) link.setAttribute("aria-current", "location");
      else link.removeAttribute("aria-current");
      link.hidden = wide.matches && longList && heading !== chapter && chapter !== active?.chapter;
    }
    revealCurrent();
  }

  function revealCurrent() {
    if (!current || !wide.matches || !details.open || panel.querySelector("a:focus")) return;
    const top = current.link.getBoundingClientRect().top - panel.getBoundingClientRect().top;
    if (top < details.querySelector("summary").offsetHeight || top + current.link.offsetHeight > panel.clientHeight) {
      panel.scrollTop += top - panel.clientHeight / 2;
    }
  }

  function arrangeSections() {
    details.open = wide.matches;
    current = null;
    syncSections();
  }

  if (sections.length) {
    panel.hidden = false;
    document.querySelector('.skip[href="#sections"]').hidden = false;
    arrangeSections();
    wide.addEventListener("change", arrangeSections);
    panel.addEventListener("click", event => {
      if (!wide.matches && event.target.closest("a")) details.open = false;
    });
    window.addEventListener("scroll", syncSections, {passive: true});
    details.addEventListener("toggle", revealCurrent);
    window.addEventListener("resize", () => {
      syncSections();
      revealCurrent();
    });
    window.addEventListener("load", syncSections);
    window.addEventListener("hashchange", syncSections);
  }
})();

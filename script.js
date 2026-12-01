(() => {
  // Year in footer
  const y = document.getElementById("year");
  if (y) y.textContent = new Date().getFullYear();

  // Mobile nav
  const toggle = document.querySelector(".nav-toggle");
  const nav = document.getElementById("nav");
  if (toggle && nav) {
    toggle.addEventListener("click", () => {
      const open = nav.classList.toggle("open");
      toggle.setAttribute("aria-expanded", String(open));
      document.body.style.overflow = open ? "hidden" : "";
    });
  }

  // Home slideshow
  const show = document.querySelector("[data-slideshow]");
  if (show) {
    const slides = [...show.children];
    let i = 0;
    if (slides.length > 1) {
      setInterval(() => {
        slides[i].classList.remove("is-active");
        i = (i + 1) % slides.length;
        slides[i].classList.add("is-active");
      }, 5500);
    }
  }

  // Lightbox
  const links = [...document.querySelectorAll("[data-lightbox]")];
  if (links.length) {
    const lb = document.createElement("div");
    lb.className = "lightbox";
    lb.hidden = true;
    lb.setAttribute("role", "dialog");
    lb.setAttribute("aria-modal", "true");
    lb.innerHTML =
      '<img alt=""><button class="lb-close" aria-label="Close">×</button>' +
      '<button class="lb-prev" aria-label="Previous">‹</button>' +
      '<button class="lb-next" aria-label="Next">›</button><div class="lb-count"></div>';
    document.body.appendChild(lb);
    const img = lb.querySelector("img");
    const count = lb.querySelector(".lb-count");
    let cur = 0;
    let lastFocus = null;

    const go = (n) => {
      cur = (n + links.length) % links.length;
      img.src = links[cur].getAttribute("href");
      img.alt = links[cur].querySelector("img")?.alt || "";
      count.textContent = `${cur + 1} / ${links.length}`;
    };
    const open = (n) => {
      lastFocus = document.activeElement;
      go(n);
      lb.hidden = false;
      document.body.style.overflow = "hidden";
      lb.querySelector(".lb-close").focus();
    };
    const close = () => {
      lb.hidden = true;
      document.body.style.overflow = "";
      lastFocus?.focus();
    };

    links.forEach((a, n) =>
      a.addEventListener("click", (ev) => {
        ev.preventDefault();
        open(n);
      })
    );
    lb.querySelector(".lb-close").onclick = close;
    lb.querySelector(".lb-prev").onclick = () => go(cur - 1);
    lb.querySelector(".lb-next").onclick = () => go(cur + 1);
    lb.addEventListener("click", (ev) => { if (ev.target === lb) close(); });
    document.addEventListener("keydown", (ev) => {
      if (lb.hidden) return;
      if (ev.key === "Escape") close();
      if (ev.key === "ArrowLeft") go(cur - 1);
      if (ev.key === "ArrowRight") go(cur + 1);
    });
    let sx = null;
    lb.addEventListener("touchstart", (ev) => { sx = ev.touches[0].clientX; }, { passive: true });
    lb.addEventListener("touchend", (ev) => {
      if (sx === null) return;
      const dx = ev.changedTouches[0].clientX - sx;
      if (Math.abs(dx) > 50) go(cur + (dx < 0 ? 1 : -1));
      sx = null;
    });
  }

  // Album search
  const search = document.querySelector("[data-album-search]");
  if (search) {
    const albums = [...document.querySelectorAll(".album")];
    const none = document.querySelector(".no-results");
    search.addEventListener("input", () => {
      const q = search.value.trim().toLowerCase();
      let shown = 0;
      albums.forEach((a) => {
        const match = !q || a.dataset.title.includes(q);
        a.hidden = !match;
        if (match) shown++;
      });
      if (none) none.hidden = shown > 0;
    });
  }

  // Forms: Formspree (if configured) or fall back to the visitor's email app
  document.querySelectorAll("form.form").forEach((form) => {
    const status = form.querySelector(".form-status");
    form.addEventListener("submit", async (ev) => {
      ev.preventDefault();
      const data = new FormData(form);
      const to = form.dataset.mailto;
      if (to) {
        const body = [...data.entries()]
          .filter(([, v]) => String(v).trim())
          .map(([k, v]) => `${k.charAt(0).toUpperCase()}${k.slice(1).replace(/_/g, " ")}: ${v}`)
          .join("\n");
        window.location.href =
          `mailto:${to}?subject=${encodeURIComponent(form.dataset.subject || "Website message")}` +
          `&body=${encodeURIComponent(body)}`;
        status.textContent = "Opening your email app…";
        return;
      }
      status.textContent = "Sending…";
      try {
        const res = await fetch(form.action, {
          method: "POST",
          body: data,
          headers: { Accept: "application/json" },
        });
        if (!res.ok) throw new Error();
        form.reset();
        status.textContent = "Thank you! Your message has been sent.";
      } catch {
        status.textContent = "Sorry, something went wrong. Please try again or email me directly.";
      }
    });
  });
})();

// Fragment links keep each platform shareable and work without the preview.
(() => {
  const catalogue = document.querySelector("#catalogue");
  const groups = Array.from(catalogue.querySelectorAll(".collection"));
  const links = Array.from(document.querySelectorAll(".platforms a"));
  const wide = matchMedia("(min-width: 800px)");
  const aliases = { modelling: "revit", "model-data": "revit", drawings: "revit",
    clashes: "navisworks", delivery: "revit", cloud: "web" };
  function preview(row) {
    if (!wide.matches) return;
    const group = row.closest(".collection");
    const panel = group.querySelector(".inspection");
    group.querySelector(".is-current")?.classList.remove("is-current");
    row.classList.add("is-current");
    const link = document.createElement("a");
    link.href = row.href;
    const title = document.createElement("strong");
    title.textContent = row.querySelector(".entry-title").textContent + " ↗";
    const text = document.createElement("p");
    text.textContent = row.querySelector(".entry-detail").textContent;
    link.append(row.querySelector(".entry-screen").cloneNode(true), title, text);
    panel.replaceChildren(link);
    panel.hidden = false;
  }
  function show(group) {
    groups.forEach(item => { item.hidden = item !== group; });
    links.forEach(link => {
      if (link.hash === "#" + group.id) link.setAttribute("aria-current", "true");
      else link.removeAttribute("aria-current");
    });
    preview(group.querySelector(".is-current") || group.querySelector(".entry"));
  }
  function restore() {
    const key = location.hash.slice(1);
    const group = groups.find(item => item.id === (aliases[key] || key));
    if (group) {
      show(group);
      document.getElementById("work").scrollIntoView({behavior: "instant"});
    } else if (!catalogue.querySelector(".collection:not([hidden])")) {
      show(groups[0]);
    }
  }
  for (const link of links) {
    link.addEventListener("click", event => {
      if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      if (location.hash !== link.hash) history.pushState(null, "", link.hash);
      show(document.getElementById(link.hash.slice(1)));
    });
  }
  for (const row of catalogue.querySelectorAll(".entry")) {
    row.addEventListener("pointerenter", event => { if (event.pointerType === "mouse") preview(row); });
    row.addEventListener("focus", () => preview(row));
  }
  catalogue.classList.add("enhanced");
  show(groups[0]);
  restore();
  addEventListener("hashchange", restore);
  wide.addEventListener("change", () => show(catalogue.querySelector(".collection:not([hidden])")));
})();

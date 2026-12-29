const portfolio = "https://bimplusai.com/";

// A retired project with a matching public walkthrough has a permanent destination.
// Never forward old query strings, and keep subscriber-only media behind the sign-in flow.
const tutorials = new Map([
  ["acc-integrations", "acc-backup-version-restore"],
  ["batch-tools", "bim-batch-change-baseline"],
  ["bim-analytics", "bim-project-health-score"],
  ["bim-batch", "bim-batch-change-baseline"],
  ["bimnox", "bim-batch-change-baseline"],
  ["boq-builder", "boq-builder-opening-deductions"],
  ["clash-assist", "clash-assist-linked-beams"],
  ["clash-management", "clash-organizer-status-transfer"],
  ["clash-matrix", "clash-matrix-rule-precedence"],
  ["clear-height", "clear-height-linked-ducts"],
  ["component-catalog", "component-catalog-host-walls"],
  ["coordinate-check", "coordinate-check-ifc-offset"],
  ["genq", "boq-builder-opening-deductions"],
  ["group-membership", "group-membership-nested-selection"],
  ["handover-cleanup", "handover-cleanup-protected-views"],
  ["interior-finishes", "interior-finishes-room-overrides"],
  ["legend-builder", "legend-builder-sheet-scope"],
  ["linked-callouts", "linked-callouts-renumbering"],
  ["mep-connect", "mep-connect-offset-validation"],
  ["model-health", "bim-batch-change-baseline"],
  ["opening-requests", "opening-requests-revisions"],
  ["parameter-standard", "parameter-standard-guid-collision"],
  ["parameter-transfer", "parameter-transfer-door-room-side"],
  ["qubecta", "boq-builder-opening-deductions"],
  ["revit-batch", "bim-batch-change-baseline"],
  ["rifadex", "interior-finishes-room-overrides"],
  ["rimacos", "clash-matrix-rule-precedence"],
  ["schema-link", "schema-link-duplicate-marks"],
  ["sheet-bulk-export", "sheet-bulk-export-gates"],
  ["speckle-llm", "askbim-ifc-bcf-roundtrip"],
  ["speckle-viewer", "speckle-viewer-missing-rooms"],
  ["value-harmonizer", "value-harmonizer-conflicts"],
  ["view-sheet-standard", "view-sheet-standard-sheet-code"],
  ["wip-to-shared", "wip-to-shared-version-preview"],
  ["workset-assistant", "workset-assistant-exceptions"],
]);

export async function onRequest({ request, next }) {
  const url = new URL(request.url);
  const path = url.pathname;
  const legacy = /^\/projects?\/([a-z0-9-]+)(?:\.html)?\/?$/i.exec(path);
  const tutorial = legacy && tutorials.get(legacy[1].toLowerCase());
  if (tutorial) return Response.redirect(portfolio + "guides/" + tutorial, 301);
  if (/^\/(?:work|portfolio|projects?)(?:\.html)?(?:\/|$)/i.test(path)) {
    return new Response(null, {
      status: 302,
      headers: { Location: portfolio, "Cache-Control": "no-store" },
    });
  }
  // Older bookmarks may still request the original favicon.
  if (path === "/assets/portfolio.svg") {
    return Response.redirect(new URL("/assets/favicon.svg", url), 302);
  }
  // Old screenshots and share cards should not be served by a stale cache.
  if ((path.startsWith("/img/") && path !== "/img/headshot.jpg") ||
      /^\/(?:og|video|assets\/figures)\//.test(path) ||
      path === "/assets/layers.svg" || path === "/assets/catalogue.js" || path === "/assets/workflow.html") {
    return new Response(null, {
      status: 410,
      headers: { "Cache-Control": "no-store", "X-Robots-Tag": "noindex" },
    });
  }
  if (url.hostname === "www.mohamedkmahdy.com") {
    url.hostname = "mohamedkmahdy.com";
    return Response.redirect(url.toString(), 301);
  }
  return next();
}

// Temporary redirects keep bookmarks usable until these plugins return.
const pausedPlugins = new Set([
  "auto-joiner",
  "worksets-manager",
  "transfer-types",
  "revit-transmitter",
  "panel-generator",
  "panel-drawings",
  "panel-scheduler",
  "panel-tagger",
]);

// Removed assets may remain cached after a deployment.
const retiredMedia = new Set([
  "/img/auto-joiner.png",
  "/img/image54.png",
  "/img/image55.jpeg",
  "/img/image56.jpeg",
  "/img/image57.jpeg",
  "/img/image58.jpeg",
  "/img/panel-drawings.png",
  "/img/panel-generator.png",
  "/img/panel-scheduler.png",
  "/img/panel-tagger.png",
  "/img/revit-transmitter.png",
  "/img/transfer-types.png",
  "/img/worksets-manager.png",
  "/og/auto-joiner.png",
  "/og/panel-drawings.png",
  "/og/panel-generator.png",
  "/og/panel-scheduler.png",
  "/og/panel-tagger.png",
  "/og/revit-transmitter.png",
  "/og/transfer-types.png",
  "/og/worksets-manager.png",
  "/video/auto-joiner.mp4",
  "/video/revit-transmitter.mp4",
  "/video/transfer-types.mp4",
  "/video/worksets-manager.mp4",
  "/video/boq-builder-earlier.mp4",
  "/video/finishes-drawer.mp4",
  "/video/finishes-manager.mp4",
  "/video/materials-manager.mp4",
  "/video/uniformat-assigner.mp4",
]);

// Send www.mohamedkmahdy.com to the bare domain, keeping the path and query.
export async function onRequest({ request, next }) {
  const url = new URL(request.url);
  if (url.hostname === "www.mohamedkmahdy.com") {
    url.hostname = "mohamedkmahdy.com";
    return Response.redirect(url.toString(), 301);
  }
  const project = url.pathname.match(/^\/projects\/([a-z0-9-]+)(?:\.html)?\/?$/);
  if (project && pausedPlugins.has(project[1])) {
    return new Response(null, {
      status: 302,
      headers: { Location: "/work#revit", "Cache-Control": "no-store" },
    });
  }
  if (retiredMedia.has(url.pathname)) {
    return new Response(null, { status: 410, headers: { "Cache-Control": "no-store" } });
  }
  return next();
}

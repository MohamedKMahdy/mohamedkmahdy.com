// Retired videos can still be present in the edge cache after a deployment.
const retiredVideos = new Set([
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
  if (retiredVideos.has(url.pathname)) {
    return new Response(null, { status: 410, headers: { "Cache-Control": "no-store" } });
  }
  return next();
}

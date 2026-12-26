const portfolio = "https://bimplusai.com/";

// The profile is the only page on this domain. Send old project bookmarks
// to the portfolio without forwarding any query parameters.
export async function onRequest({ request, next }) {
  const url = new URL(request.url);
  const path = url.pathname;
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

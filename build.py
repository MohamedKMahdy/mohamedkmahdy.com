#!/usr/bin/env python3
"""Build the single-page personal site. All portfolio content lives on BIMplusAI."""
import hashlib
import html
import json
import re
from pathlib import Path

SITE = Path(__file__).resolve().parent
NAME  = "Mohamed K. Mahdy"
HANDLE = "mohamedkmahdy"
AR_NAME = "محمد مهدي"
ROLE  = "BIM &amp; AI Solutions Architect"
BASE  = "https://mohamedkmahdy.com"
DOMAIN = "mohamedkmahdy.com"  # written to CNAME; the repository is github.com/MohamedKMahdy/mohamedkmahdy.com
EMAIL = "mohamedkmahdy@outlook.com"
LINKEDIN = "https://www.linkedin.com/in/mohamedkmahdy/"
GITHUB = "https://github.com/MohamedKMahdy"
X_PROFILE = "https://x.com/mohamedkmahdy"
BIMPLUSAI = "https://bimplusai.com/"
# Add only a verified public ORCID and published bibliographic metadata.
RESEARCHGATE_URL = "https://www.researchgate.net/profile/Mohamed-Mahdy-33"
ORCID_URL = "https://orcid.org/0009-0001-8593-0017"
PAPER = None  # When live, use a dict with title, doi and authors (in published order).
VERIFICATION = '<meta name="google-site-verification" content="Gh_Y4zDJrPsQuyGixeHalLNtRG6ToXv2HcZ_dXotk8M">\n'

def asset(name):
    return (SITE / "assets" / name).read_text(encoding="utf-8").strip()


def versioned(name):
    revision = hashlib.sha256((SITE / name).read_bytes()).hexdigest()[:12]
    return f"{name}?v={revision}"


def research_links():
    links = []
    if ORCID_URL:
        if not re.fullmatch(r"https://orcid\.org/(?:[0-9]{4}-){3}[0-9]{3}[0-9X]", ORCID_URL):
            raise ValueError("Check the ORCID URL")
        links.append(f'<a href="{ORCID_URL}" rel="me">ORCID</a>')
    links.append(f'<a href="{RESEARCHGATE_URL}" rel="me">ResearchGate</a>')
    if PAPER:
        if not re.fullmatch(r"10\.[0-9]{4,9}/[^\s]+", PAPER["doi"]) or NAME not in PAPER["authors"]:
            raise ValueError("Check the DOI and published author list")
        links.append(f'<a href="{html.escape(doi_url())}">{html.escape(PAPER["title"])}</a>')
    return ("<p>" + " · ".join(links) + "</p>") if links else ""


def doi_url():
    from urllib.parse import quote
    return "https://doi.org/" + quote(PAPER["doi"], safe="/")


def person_ld(ar=False):
    # Structured data (schema.org) for search engines: who the site belongs to. Facts only.
    data = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebSite", "@id": BASE + "/#website", "url": BASE + "/", "name": NAME, "alternateName": HANDLE, "inLanguage": ["en", "ar"],
         "publisher": {"@id": BASE + "/#person"}},
        {"@type": "ProfilePage", "@id": BASE + "/#profile", "url": BASE + "/", "isPartOf": {"@id": BASE + "/#website"},
         "name": NAME + " | " + html.unescape(ROLE), "mainEntity": {"@id": BASE + "/#person"}},
        {"@type": "Person", "@id": BASE + "/#person", "name": NAME, "url": BASE + "/",
         "alternateName": [AR_NAME, HANDLE, "@" + HANDLE, "Mohamed K Mahdy", "Mohamed Mahdy", "Mahdy", "Mohamed Khaled Mohamed Ali Mahdy"],
         "givenName": "Mohamed", "familyName": "Mahdy",
         "mainEntityOfPage": {"@id": BASE + "/#profile"},
         "description": "BIM & AI Solutions Architect in Munich who builds software for architects and engineers and publishes BIMplusAI.",
         "knowsAbout": ["Building information modeling", "Revit automation", "Artificial intelligence", "Digital transformation"],
         "image": BASE + "/img/headshot.jpg", "jobTitle": html.unescape(ROLE),
          "address": {"@type": "PostalAddress", "addressLocality": "Munich", "addressCountry": "DE"},
         "affiliation": {"@type": "CollegeOrUniversity", "name": "Technical University of Munich"},
         "alumniOf": {"@type": "CollegeOrUniversity", "name": "Alexandria University"},
         "sameAs": [LINKEDIN, GITHUB, X_PROFILE]},
        {"@type": "WebSite", "@id": BIMPLUSAI + "#website", "name": "BIMplusAI",
         "url": BIMPLUSAI, "publisher": {"@id": BASE + "/#person"}}]}
    graph = data["@graph"]
    profile = graph[1]
    profile["inLanguage"] = "ar" if ar else "en"
    if ar:
        profile.update({"@id": BASE + "/ar/#profile", "url": BASE + "/ar/",
                        "name": AR_NAME + " | " + html.unescape(ROLE)})
    person = next(item for item in graph if item["@type"] == "Person")
    if ORCID_URL:
        person["sameAs"].append(ORCID_URL)
    person["sameAs"].extend([RESEARCHGATE_URL, BIMPLUSAI + "authors/mohamedkmahdy"])
    if PAPER:
        graph.append({"@type": "ScholarlyArticle", "@id": doi_url(), "url": doi_url(),
                      "name": PAPER["title"], "identifier": PAPER["doi"],
                      "author": [{"@id": person["@id"]} if name == NAME else
                                 {"@type": "Person", "name": name} for name in PAPER["authors"]]})
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False).replace("<", "\\u003c") + '</script>\n'

def contact_card():
    lines = [
        "BEGIN:VCARD", "VERSION:3.0", "N:Mahdy;Mohamed;K.;;", f"FN:{NAME}",
        "TITLE:" + html.unescape(ROLE), f"EMAIL;TYPE=INTERNET:{EMAIL}",
        f"URL:{BASE}/", f"URL:{LINKEDIN}", f"URL:{GITHUB}", f"URL:{X_PROFILE}", f"URL:{BIMPLUSAI}",
        "ADR;TYPE=WORK:;;;Munich;;;Germany", "END:VCARD", "",
    ]
    return "\r\n".join(lines).encode("utf-8")


def build_index(ar=False):
    name = AR_NAME if ar else NAME
    lang, direction = ("ar", "rtl") if ar else ("en", "ltr")
    url = BASE + ("/ar/" if ar else "/")
    location = "ميونخ، ألمانيا" if ar else "Munich, Germany"
    description = (f"محمد مهدي (@{HANDLE})، مهندس حلول نمذجة معلومات البناء والذكاء الاصطناعي في ميونخ. تعرّف على أبحاثي وأدواتي ودروسي على BIMplusAI."
                   if ar else f"{NAME} (@{HANDLE}), {ROLE} in Munich. Explore BIMplusAI or connect on LinkedIn, GitHub and X.")
    switch = ('<a class="save language" href="/" lang="en" hreflang="en">English</a>' if ar else
              '<a class="save language" href="/ar/" lang="ar" hreflang="ar">العربية</a>')
    bio = f"""
      <p>أطوّر برمجيات وأنظمة ذكاء اصطناعي للمعماريين والمهندسين. في شركة Sweco، أساعد فرق المشاريع على التخطيط للتحوّل الرقمي وتحديد المهام التي يمكن أتمتتها.</p>
      <p>في بحثي بجامعة ميونخ التقنية، درست كيف يمكن للذكاء الاصطناعي أن يتعلّم أسلوب المصمّم من سجلّات Revit، ثم يؤتمت الخطوات المتكرّرة.</p>{research_links()}
      <p>أنشر <a href="{BIMPLUSAI}" lang="en">BIMplusAI</a>، وهي نشرة مجانية ومنصّة لعرض مشاريع نمذجة معلومات البناء والذكاء الاصطناعي. يمكنك قراءة <a href="{BIMPLUSAI}authors/mohamedkmahdy" hreflang="en">دروسي عن استخدام الأدوات</a> بالإنجليزية أو مشاركة مشروعك.</p>
    """ if ar else f"""
      <p>I build software and AI systems for architects and engineers. At Sweco, I help project teams plan their digital transformation and decide what to automate.</p>
      <p>My research at the Technical University of Munich explored how AI can learn a designer’s Revit workflow and automate it.</p>{research_links()}
      <p>I also run BIMplusAI, a free newsletter and project showcase. Read my <a href="{BIMPLUSAI}authors/mohamedkmahdy">BIM software tutorials</a>, explore the projects or share yours at <a href="{BIMPLUSAI}">{BIMPLUSAI.rstrip("/")}</a></p>
    """
    og = versioned("og-image.png")
    return f"""<!doctype html>
<html lang="{lang}" dir="{direction}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{name} | {ROLE}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="{BASE}/">
<link rel="alternate" hreflang="ar" href="{BASE}/ar/">
<link rel="alternate" hreflang="x-default" href="{BASE}/">
<meta property="og:title" content="{name} | {ROLE}">
<meta property="og:description" content="{description}">
<meta property="og:type" content="profile">
<meta property="profile:username" content="{HANDLE}">
<meta property="og:url" content="{url}">
<meta property="og:site_name" content="{NAME}">
<meta property="og:image" content="{BASE}/{og}">
<meta property="og:image:alt" content="{name} | {location}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:creator" content="@mohamedkmahdy">
<meta name="twitter:image" content="{BASE}/{og}">
<link rel="icon" type="image/svg+xml" href="/{versioned('assets/favicon.svg')}">
<link rel="preload" href="/assets/inter.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/{versioned('profile.css')}">
{person_ld(ar)}{VERIFICATION}</head>
<body>
<a class="skip" href="#main">{"انتقل إلى المحتوى" if ar else "Skip to content"}</a>
<main id="main">
  <article aria-labelledby="name">
    <header class="identity">
      <img class="portrait" src="/{versioned('img/headshot.jpg')}" alt="{name}" width="82" height="82">
      <div>
        <h1 id="name">{name}</h1>
        <div class="meta">
          <p class="role" dir="ltr" lang="en">{ROLE}</p>
          <p class="place"><svg aria-hidden="true" viewBox="0 0 24 24"><path d="M20 10c0 5-8 12-8 12S4 15 4 10a8 8 0 1 1 16 0Z"/><circle cx="12" cy="10" r="2.8"/></svg>{location}</p>
        </div>
      </div>
    </header>
    <div class="bio" id="about">
      {bio.strip()}
    </div>
    <nav id="contact" aria-label="{'التواصل والأعمال' if ar else 'Contact and work'}">
      <a href="mailto:{EMAIL}" title="{EMAIL}"><svg aria-hidden="true" viewBox="0 0 24 24"><rect x="2.3" y="4.5" width="19.4" height="15" rx="3"/><path d="m3.3 6 7.1 5.6q1.6 1.3 3.2 0L20.7 6"/></svg><span>{"البريد الإلكتروني" if ar else "Email"}</span></a>
      <a rel="me" href="{LINKEDIN}"><svg aria-hidden="true" viewBox="0 0 24 24"><rect x="2.5" y="2.5" width="19" height="19" rx="4"/><path d="M7.3 10.6v6.2M7.3 7.3v.05M11.5 16.8v-6.2M11.5 13.3a2.7 2.7 0 0 1 5.4 0v3.5" stroke-width="1.85"/></svg><span>LinkedIn</span></a>
      <a rel="me" href="{GITHUB}"><svg aria-hidden="true" viewBox="0 0 24 24"><path d="M8.8 21.4c-4.1 1.3-4-1.6-5.7-2.6m11.8 3.1v-3.1c.1-1-.2-2-1-2.7 3.4-.4 6.9-1.5 6.9-7.1a5.3 5.3 0 0 0-1.5-3.8 5 5 0 0 0-.1-3.7s-1.2-.4-3.9 1.5a13.6 13.6 0 0 0-6.6 0C6 1.1 4.8 1.5 4.8 1.5a5 5 0 0 0-.1 3.7A5.3 5.3 0 0 0 3.2 9c0 5.6 3.5 6.7 6.9 7.1a3.7 3.7 0 0 0-1.1 2.7v3.1"/></svg><span>GitHub</span></a>
      <a class="x-profile" rel="me" href="{X_PROFILE}" aria-label="X, @mohamedkmahdy" title="X · @mohamedkmahdy"><svg aria-hidden="true" viewBox="0 0 24 24"><path fill-rule="evenodd" d="M2 2.2h5.94l5.48 7.24 6.24-7.24h2.08l-7.36 8.53L22.5 21.8h-5.96l-5.87-7.94-6.86 7.94H1.7l7.99-9.24Zm2.91 1.52 12.36 16.56h2.26L7.16 3.72Z"/></svg></a>
      <a class="portfolio" id="work" href="{BIMPLUSAI}" title="BIMplusAI · {'سجّل الدخول لعرض المشاريع' if ar else 'Sign in to view projects'}">
        {"تصفّح أعمالي" if ar else "View portfolio"}
        <svg aria-hidden="true" viewBox="0 0 24 24"><path d="M5 19 19 5M6 5H19V18"/></svg>
      </a>
    </nav>
  </article>
  <footer>
    <a class="save" download="Mohamed-K-Mahdy.vcf" href="/Mohamed-K-Mahdy.vcf"><svg aria-hidden="true" viewBox="0 0 24 24"><circle cx="9" cy="7" r="4"/><path d="M2 20v-1a6 6 0 0 1 6-5h2a6 6 0 0 1 6 5v1M19 6v6m-3-3h6"/></svg><span>{"حفظ بياناتي" if ar else "Save contact"}</span></a>
    {switch}
    <a class="save" dir="ltr" rel="me" href="{X_PROFILE}" aria-label="X profile, @{HANDLE}"><span>@{HANDLE}</span></a>
  </footer>
</main>
<script>
// Redirect bookmarked platform sections from the former catalogue.
function followPortfolioBookmark() {{
  const platforms = ["revit", "desktop", "web", "navisworks", "speckle", "power-bi", "modelling",
    "model-data", "drawings", "clashes", "delivery", "cloud"];
  if (platforms.includes(location.hash.slice(1))) location.replace("{BIMPLUSAI}");
}}
followPortfolioBookmark();
addEventListener("hashchange", followPortfolioBookmark);
</script>
</body></html>
"""


def build():
    css = asset("tokens.css") + "\n\n" + asset("profile.css") + "\n"
    (SITE / "profile.css").write_text(css, encoding="utf-8")
    (SITE / "index.html").write_text(build_index(), encoding="utf-8")
    (SITE / "ar").mkdir(exist_ok=True)
    (SITE / "ar/index.html").write_text(build_index(ar=True), encoding="utf-8")
    (SITE / "Mohamed-K-Mahdy.vcf").write_bytes(contact_card())
    (SITE / "sitemap.xml").write_text(f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>{BASE}/</loc></url>
  <url><loc>{BASE}/ar/</loc></url>
</urlset>
""", encoding="utf-8")
    (SITE / "404.html").write_text(f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>Page not found | {NAME}</title>
<link rel="stylesheet" href="/{versioned('profile.css')}">
</head>
<body>
<main><article>
  <h1>Page not found</h1>
  <p class="bio">You can return to my profile or visit my portfolio on BIMplusAI.</p>
  <nav aria-label="Continue"><a href="/">My profile</a><a class="portfolio" href="{BIMPLUSAI}">View portfolio ↗</a></nav>
</article></main>
</body>
</html>
""", encoding="utf-8")
    print("Built personal profile, contact card and bilingual sitemap.")


if __name__ == "__main__":
    build()

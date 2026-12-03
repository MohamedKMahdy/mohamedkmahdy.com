#!/usr/bin/env python3
"""Static site generator for mohamedkmahdy.com (hosted on Cloudflare Pages, deployed on every push to main).
Run: python3 build.py   (from the site/ directory)"""
import os, re, html, hashlib, json

SITE = os.path.dirname(os.path.abspath(__file__))
OUT_PROJ = os.path.join(SITE, 'projects')

NAME  = "Mohamed K. Mahdy"
ROLE  = "BIM &amp; AI Solutions Architect"
LEDE  = "Revit and Navisworks add-ins, batch automation, cloud integrations and AI tools on BIM data."
BASE  = "https://mohamedkmahdy.com"
DOMAIN = "mohamedkmahdy.com"  # written to CNAME; the repository is github.com/MohamedKMahdy/mohamedkmahdy.com
EMAIL = "mohamedkmahdy@outlook.com"
LINKEDIN = "https://www.linkedin.com/in/mohamedkmahdy/"
GITHUB = "https://github.com/MohamedKMahdy"

# Filter chips on the index; each project lists the keys it belongs to in `cats`.
CATS = [("revit","Revit"), ("clash","Navisworks &amp; clashes"), ("cloud","Cloud &amp; web"),
        ("data","Data &amp; dashboards"), ("ai","AI")]
# Shown large under "Selected work", one per area of expertise; the rest go in the "More projects" grid.
FEATURED = ["bim-batch", "speckle-llm", "aps-raumbuch"]

# ---------------------------------------------------------------- projects
P = [
dict(slug="bim-batch", title="BIM Batch", tag="Revit 2023 to 2027 · batch", cats="revit cloud",
  card="Runs model checks and exports across dozens of Revit models on a schedule, without anyone at the computer.",
  head="Scheduled checks and exports across many Revit models.",
  stack=["C#", ".NET Framework 4.8 / .NET 8 / .NET 10", "Revit API", "WPF", "Autodesk Platform Services", "Windows Task Scheduler"],
  body=["<strong>BIM Batch</strong> is a desktop application with a companion add-in that runs inside Revit without a window. It performs seven tasks in a single pass: an Autodesk Model Checker run, IFC and NWC exports, PDF and DWG exports of the sheets, a model health report and a change report. It starts the appropriate installed version of Revit in the background, opens each model once, runs every selected task and closes the model without saving.",
        "Models are taken from four sources: selected models in Autodesk Construction Cloud (ACC), an entire ACC folder, a local or network folder, or a fixed list of files. Folders are read again at every run, so newly added models are included, and the results can be uploaded back to ACC.",
        "A model that has not changed since the last successful run is skipped. All output is written to a single folder, together with a history workbook for Excel and Power BI and an optional Teams message after each run.",
        "The same codebase also produces three single-task applications: <strong>Bulk Model Checker</strong>, <strong>IFC Bulk Export</strong> and <strong>NWC Bulk Export</strong>. <strong>Sheet Bulk Export</strong> is a separate application with the same design for the PDF and DWG export of sheets.",
        "One codebase covers Revit 2023 to 2027 and directs each model to an installed version of Revit that can open it. The interface is available in German and English, and installation is per user, without administrator rights."],
  result="",
  hl="<strong>One codebase</strong> covers Revit 2023 to 2027 and directs each model to an installed version of Revit that can open it. The interface is available in German and English, and installation is per user, without administrator rights.",
  media=[]),  # screenshots in MEDIA below

dict(slug="aps-raumbuch", title="Raumbuch", tag="Revit + web", cats="revit cloud",
  card="Generates a room book, listing every room and its contents, directly from the building model. Available as a Revit add-in and as a web application that also opens IFC files.",
  head="Room books from Revit, Autodesk Construction Cloud or IFC.",
  stack=["C#", "Revit API", "React", "Vite", "FastAPI", "APS Viewer", "Model Derivative API", "web-ifc", "three.js"],
  body=["A Revit add-in and a web application that generate a German room book (<em>Raumbuch</em>) from the building model: a list of every room with its size, finishes and furniture.",
        "<strong>The Revit add-in</strong> (Revit 2023 to 2027) determines which room each item of furniture and equipment is located in, including items in linked models, and writes the room number and name to the item. It creates one cropped floor plan per room and exports the room book to Excel, to a PDF with one page per room, and to an interactive HTML page that works offline. The interface is available in German and English.",
        "<strong>The web application</strong> signs in to Autodesk Construction Cloud, provides access to hubs, projects and folders in every Autodesk data region, and opens a model in the browser with a floor plan alongside the 3D view. Rooms are located in the 3D model, in Autodesk's model data, or in the 2D plans where neither contains them. Furniture from the main model and all linked models is brought into one coordinate system and matched to a room by parameter, by position, or by the nearest room within 2 m.",
        "Both versions export the same formatted room book: Excel, PDF, and a single-file HTML dashboard in which the charts also act as filters.",
        "IFC files open without any login, are read in the browser and never leave the user's machine. Several files can be loaded together as one model."],
  result="",
  hl="IFC files open <strong>without any login</strong>, are read in the browser and never leave the user's machine. Several files can be loaded together as one model.",
  media=[("img","img/raumbuch-dashboard.jpg","The room book dashboard","One offline HTML file with summary tiles, charts that filter and the room table. Rendered from the real template with sample data."),
         ("imgn","img/raumbuch-panel.png","The Revit add-in panel","Model status, the three steps, the export formats and the settings, in one panel.")]),

dict(slug="clash-management", title="Clash Organizer", tag="Navisworks · clash tools", cats="clash",
  card="Groups thousands of Navisworks clashes by building zone and preserves their status and comments when a clash test is run again.",
  head="A Navisworks add-in that groups clashes by zone and transfers their status.",
  stack=["C#", "Navisworks API 2023 to 2027", "WPF", "xUnit"],
  body=["<strong>Clash Organizer</strong> is an add-in for Navisworks Manage 2023 to 2027. It has three functions.",
        "<strong>Zones.</strong> Clashes are grouped by the zone in which they are located, with one group per zone, or the zone name is placed in front of each clash name. A zone can be any 3D object: a mass, a room, or a separate zones model. The actual shape is used, not a bounding box, and where zones overlap the smallest one takes precedence.",
        "<strong>Status transfer.</strong> The status, assignee, approval, description and comments of each clash are saved and then restored to the same clashes in the same file or in another one, including from a Navisworks XML clash report. Clashes are matched first by their unique ID and then by the pair of elements.",
        "<strong>Clean-up.</strong> Clashes can be taken out of their groups again, and zone names can be removed from the clash names.",
        "Every action applies only to the selected clash tests and can be undone in one step. Where a clash could match two others, it is left unchanged."],
  result="",
  media=[("img","img/clash-organizer-zones.png","Grouping clashes by zone","Zones come from any 3D objects; a clash belongs to the zone its clash point lies in."),
         ("img","img/clash-organizer-logo.png","The Clash Organizer mark","")]),

dict(slug="clash-matrix", title="Clash Matrix", tag="openBIM · clash matrices", cats="clash",
  card="Replaces a large, manually completed clash matrix with a small set of rules, then generates the clash tests for Navisworks and for open-source tools.",
  head="A clash matrix and its clash tests, generated from rules.",
  stack=["Python", "IfcOpenShell / IfcClash", "IDS 1.0", "BCF", "Navisworks XML", "openpyxl", "pytest"],
  body=["<strong>Clash Matrix</strong> generates a complete clash matrix, and the files required to run it, from a short list of rules: search sets and clash tests for Navisworks, clash sets for the open-source IfcClash tool with BCF results, an IDS file that verifies that the models contain what the groups select on, and an Excel matrix and HTML report for the BIM execution plan.",
        "A rule defines how two sets of elements are tested against each other. Each side can be all elements, a discipline, a tag or a single group, and the most specific rule takes precedence. The matrix, the groups and the rules are edited in a browser-based editor.",
        "Groups select elements by IFC class and type, property filters and classification codes, and models are identified by their ISO 19650 file names, so the same matrix also runs on open tools."],
  result="A conventional 133-group matrix of <strong>8,778 cells</strong> is reproduced from <strong>4 rules</strong>, and the merged output requires <strong>79 clash tests</strong> instead of 8,778.",
  media=[("img","img/clash-matrix-editor.jpg","The matrix editor","Discipline matrix, the rule behind each cell, and the group pairs it decides.")]),

dict(slug="speckle-llm", title="AskBIM", tag="Speckle · local AI", cats="ai cloud",
  card="Answers questions about a 3D building model in plain language, directly in the model's comment threads. It runs on a local AI model, so project data remains on the machine.",
  head="Natural-language questions on building models.",
  stack=["Python", "FastAPI", "Speckle (GraphQL, webhooks, specklepy)", "Ollama", "Llama 3.1", "SQLite"],
  body=["<strong>AskBIM</strong> answers plain-language questions about a 3D building model within the comment threads of Speckle, an open platform for sharing 3D building models. It runs on a <strong>local Llama model through Ollama</strong>, so model data and project documents stay on the machine. First built in 2023 and rebuilt in 2026.",
        "A question about a selected element or about the whole model is answered from the element properties and any attached specification PDF, with page references. Each new model version is checked against rules derived from the specification. Every failing rule receives its own thread highlighting the affected elements, and the thread is updated once a later version resolves them.",
        "The language model performs no calculations and writes no database queries. It completes a structured query plan restricted to existing field names. Code validates and executes the plan and includes the exact query and result in every reply. Rules proposed by the model are applied only after a person approves them.",
        "Native IFC files (IFC2X3, IFC4 and IFC4X3) are read locally, without a platform or an account, and the findings of a check are written as BCF topics.",
        "The project also includes a custom connector between Speckle and Revit."],
  result="",
  hl="Runs on a <strong>local Llama model through Ollama</strong>. Reads native IFC files (IFC2X3, IFC4 and IFC4X3) and writes the findings of a check as BCF topics.",
  media=[("img","img/askbim-card.png","The AskBIM mark","On white, on the dark header band and as an icon.")]),

dict(slug="boq-builder", title="BOQ Builder", tag="Revit · cost planning", cats="revit",
  card="Turns the quantities in a Revit model into a priced bill of quantities and a cost plan, exported to Excel, PDF or the German GAEB tender format.",
  head="A priced bill of quantities and a cost plan from a Revit model.",
  stack=["C#", "Revit API 2022 to 2027", ".NET Framework 4.8 / .NET 8 / .NET 10", "ClosedXML", "PDFsharp", "GAEB DA XML 3.3", "xUnit"],
  body=["<strong>BOQ Builder</strong> is an add-in for Revit 2022 to 2027. Each element type is assigned a unit, a section in the bill (CSI MasterFormat 2018, RICS NRM2 or a custom list), a group in the cost plan (UniFormat, RICS NRM1, DIN 276 or a custom list), a rate and a description. The add-in suggests these values from earlier projects, from codes already in the model, and from the name and materials of each type. Every suggestion states its basis, and nothing is changed until it has been reviewed.",
        "The add-in measures the model and produces the bill by trade and the cost plan by building element, with the cost per m² of floor area and additions for site overheads, contingency and VAT. It exports to Excel, PDF and CSV, and to <strong>GAEB DA XML</strong>, the format used by German tendering and costing software, validated against the official schemas. The cost codes are written back to the model, so that Revit schedules and IFC exports include them.",
        "The whole model is measured in one pass, with filters for construction phase, design option and floor, and linked models that are placed more than once are counted accordingly. Categories are matched by Revit's internal IDs, so the add-in works in any Revit language. Doors and windows can take their cost group from the wall or roof that hosts them, and walls and floors from whether they are external or load-bearing."],
  result="Tested inside Revit on Autodesk's Snowdon Towers sample model: <strong>392 types, 294 suggestions, 136 bill lines</strong>, a cost plan by element, and a GAEB export that passes the official 3.3 schemas.",
  media=[("img","img/boq-builder-tabs.jpg","Set up, bill and cost plan","Three numbered steps in one panel, shown with a sample model."),
         ("img","img/boq-builder-suggest-export.jpg","Suggestions and export","Each suggestion says why; exports include GAEB X83 and X82."),
         ("imgn","img/boq-builder-revit.png","Docked in Revit","DIN 276 suggestions with their checks, from the in-Revit test on the Snowdon Towers sample."),
         ("video","video/boq-builder-earlier.mp4","An earlier version","Generating a detailed bill of quantities in Excel.")]),

dict(slug="interior-finishes", title="Interior Finishes", tag="Revit · interior finishes", cats="revit",
  card="Models the wall, floor, skirting and ceiling finishes of every room in Revit and keeps them correct when the design changes.",
  head="Wall, floor, skirting and ceiling finishes modelled per room in Revit.",
  stack=["C#", "Revit API 2023 to 2027", ".NET Framework 4.8 / .NET 8 / .NET 10", "WPF", "extensible storage", "no third-party libraries"],
  body=["<strong>Interior Finishes</strong> is a Revit add-in that models the wall, floor, skirting and ceiling finishes of rooms. A finish is selected for each room, individually or for many rooms at once, in the current model or in a linked architect's model. The add-in creates a finish wall along each side of the room, a floor with cut-outs for columns and shafts, skirting that stops at doors, and a ceiling at room height. Door and window openings in the walls behind are cut through the finish walls. Lengths are displayed and entered in the project's own units.",
        "Every change is shown before anything is modelled. On a repeat run, existing finishes are updated and no duplicates are created, so tags and schedules remain valid: a new code changes the type, a room that has changed shape is remodelled, openings follow relocated doors, and a wall moved by up to 500 mm keeps its finish. A type that was changed manually is retained. The linked model is never modified.",
        "Finish types and materials are edited in a table or in Excel, where a new row creates a new type, with an optional naming convention. A single settings file holds the company standard."],
  result="Tested end to end inside Revit, with 57 checks in Revit 2026: modelling, remodelling, manual edits, door openings, a moved and rotated linked model, and an Excel round trip. <strong>One codebase for Revit 2023 to 2027</strong>, with no third-party libraries.",
  media=[("img","img/interior-finishes-room-finishes.png","Room Finishes","Codes per room from a linked model, then save and draw. Captured in Revit 2026."),
         ("imgn","img/interior-finishes-ribbon.png","The Interior Finishes ribbon panel","Four tools: Room Finishes, Finish Types, Finish Materials and Settings."),
         ("img","img/interior-finishes-finish-types.png","Finish Types","Edit types here or in Excel; a row marked NEW creates a new type."),
         ("img","img/interior-finishes-materials.png","Finish Materials","The same table and Excel round trip for materials."),
         ("img","img/interior-finishes-settings.png","Settings","The company standard: finish parameters, types, materials, naming and Excel."),
         ("video","video/finishes-drawer.mp4","An earlier version: drawing finishes","Reads room finishes and draws the walls, floors and skirting."),
         ("video","video/finishes-manager.mp4","An earlier version: finish types","Finish types exported, edited in Excel and written back to the model."),
         ("video","video/materials-manager.mp4","An earlier version: finish materials","The same round trip for finish materials.")]),

dict(slug="revit-add-ins", title="Revit Productivity Add-ins", tag="Revit 2023 to 2027 · 10 tools", cats="revit cloud",
  card="Nine Revit add-ins and one web app for Autodesk Docs: clash bypasses, pipe and duct connections, parameter values, component catalogs, legends, linked callouts and model handover.",
  head="Nine Revit add-ins and one web app for Autodesk Docs.",
  stack=["C#", ".NET Framework 4.8 / .NET 8 / .NET 10", "Revit API", "WPF", "ASP.NET Core", "Autodesk Platform Services"],
  body=["Ten tools developed in 2026: nine add-ins for Revit 2023 to 2027 and one web app for Autodesk Docs. Most of the add-ins open a docked panel in German or English, show a preview before anything changes, and apply their changes in one step that Undo reverses. Linked models are only read.",
        "Each add-in has builds for .NET Framework 4.8 (Revit 2023 and 2024), .NET 8 (Revit 2025 and 2026) and .NET 10 (Revit 2027), unit tests that run without Revit, and a per-user installer that needs no administrator rights."],
  result="",
  tiles="img/revit-add-ins.png",
  media=[]),

dict(slug="acc-integrations", title="ACC Backup", tag="ACC · backups", cats="cloud",
  card="Copies Autodesk Construction Cloud projects to a local drive every week, downloading only what has changed.",
  head="Weekly local backups of Autodesk Construction Cloud projects.",
  stack=["C#", ".NET 8", "WPF", "Autodesk Platform Services (PKCE)", "Data Management API"],
  body=["<strong>ACC Backup</strong> is a desktop application that keeps dated copies of Autodesk Construction Cloud and BIM 360 projects on a local or network drive. The user selects the projects and folders, a destination and a weekly time. The latest version of every document is downloaded and the most recent backups are retained. The interface is available in German and English.",
        "Only changed documents are downloaded. An unchanged document is linked to the earlier copy (a file-system hard link), so repeat runs are fast and five backups do not require five times the space. A run counts as a backup only once its complete file list has been written.",
        "Sign-in uses PKCE, so no secret key is stored in the program. A missed backup runs at the next start, and a failed run is retried after 15 minutes, 1 hour and 4 hours.",
        "Based on Stewart Celani's MIT-licensed <a href=\"https://github.com/stewartcelani/autodesk-construction-cloud-backup\" rel=\"noopener\">autodesk-construction-cloud-backup</a>, with that history and credit retained."],
  result="",
  media=[]),  # screenshots in MEDIA below

dict(slug="family-validation", title="Family Validation", tag="Revit · content library", cats="revit",
  card="Checks and cleans entire folders of Revit families against a company standard, without anyone opening Revit.",
  head="Bulk checking and cleaning of Revit families against a company standard.",
  stack=["C#", "Revit API 2023 to 2027", "WPF", ".NET Framework 4.8 / .NET 8 / .NET 10", "no third-party libraries"],
  body=["<strong>Family Validation</strong> checks and cleans Revit families in bulk before they enter a company library or the Autodesk Content Catalog. A launcher runs Revit in the background, opens every family in a folder and checks it: the file name against the naming rules (correcting the category prefix where that is safe), imported CAD inside the family (removed, while linked CAD is kept), whether the name matches the category, required parameters, file size limits and, optionally, a classification code such as DIN 276 or Uniclass.",
        "The original is copied aside before any other step, and the family is skipped if that copy fails. Cleaned copies are written to a separate folder, originals are never changed, and a dry run produces the full report without modifying any file.",
        "The rules are maintained in a visual editor, so the owners of the standard can update them without writing code. Name patterns are assembled from blocks, and the editor does not save a rule set that the check would reject.",
        "No third-party libraries: the tool uses only .NET and the Revit API, and is built separately for the .NET version shipped with each Revit release."],
  result="",
  media=[("img","img/family-validation-logo.png","The Family Validation mark","")]),

dict(slug="cloud-revisions", title="Cloud Revisions", tag="Revit add-in", cats="revit data",
  card="Lists every revision cloud in a Revit model with its sheet and revision details, and exports the list to Excel or an offline dashboard.",
  head="A list of every revision cloud in a Revit model, exported to Excel or HTML.",
  stack=["C#", "Revit API 2023 to 2027", ".NET Framework 4.8 / .NET 8 / .NET 10", "dependency-free Excel and HTML"],
  body=["<strong>Cloud Revisions</strong> is a Revit add-in that lists every revision cloud in the open model with its view, its sheet and its full revision details: sequence, number, date, description, whether it has been issued, and by and to whom. It exports a formatted Excel workbook or a single-file HTML dashboard with filters that behave like those in Power BI.",
        "Revision clouds are annotations on the drawings, and Autodesk's online data services expose them only partly or not at all, so the data is read directly in Revit.",
        "Neither export requires Excel, an online service or internet access. The add-in writes both files itself, so they also work on restricted company networks. All functions are available in one panel on a dedicated Revit tab, in German or English."],
  result="",
  media=[("img","img/cloud-revisions-dashboard.jpg","The revision cloud dashboard","Filters by revision, view type, issue status and sheet, with linked charts. Rendered from the real template with sample data."),
         ("img","img/cloud-revisions-logo.png","The Cloud Revisions mark","")]),

dict(slug="revit-automation", title="Revit Automation Suite", tag="4 tools · video", cats="revit",
  card="Four Revit tools that automate repetitive model tasks: preparing files for issue, organising worksets, joining elements and copying types between projects.",
  head="Four Revit add-ins for routine model tasks.",
  stack=["C#", "Revit API", "WPF", "Excel interop"],
  body=["Four C# add-ins on the Revit API, each automating a routine model task: preparing models for issue, setting up worksets, joining elements and copying types between projects.",
        "The quantity and finishes tools from the same period have since developed into separate products, <a href=\"boq-builder.html\">BOQ Builder</a> and <a href=\"interior-finishes.html\">Interior Finishes</a>, and are presented on their own pages. All demonstrations below use a generic sample model."],
  result="",
  media=[("video","video/revit-transmitter.mp4","Revit-Transmitter","Detaches models with worksets kept or removed, purges unused elements and prepares files ready for issue."),
         ("video","video/worksets-manager.mp4","Worksets Manager","Creates standard worksets from Excel or by UniFormat code, then puts every element in the right one."),
         ("video","video/auto-joiner.mp4","Auto Joiner","Joins and unjoins every overlapping element of the chosen categories in one pass."),
         ("video","video/transfer-types.mp4","Transfer Types","Choose Revit projects from a folder tree and copy types and families between them in bulk."),
         ("img","img/image54.png","Auto Joiner: interface","")]),

dict(slug="bim-analytics", title="BIM Analytics", tag="Power BI · 9 dashboards", cats="data",
  card="Power BI dashboards on model health, open clashes, issues and team workload, refreshed on a schedule.",
  head="Power BI dashboards for model health, clashes, issues and resourcing.",
  stack=["Power BI", "DAX", "SharePoint", "BIM 360 / ACC", "Revizto", "Python"],
  body=["Automated Power BI dashboards and reporting pipelines for BIM coordination: model health, clash detection, open issues, ACC account administration, resourcing and team assessment.",
        "Each dashboard reads directly from project data and refreshes on a schedule. The dashboards are published as project information hubs on SharePoint.",
        "In 2026 the content of one programme's 52 Power BI files (model health across 376 Revit models, clash trends, issues and account administration) was rebuilt as <strong>BIM Project Health</strong>, one self-contained HTML page. It opens offline in any browser, does not require Power BI, and excludes all personal data.",
        "Developed and refined across three organisations."],
  result="",
  media=[("img","img/image12.png","Project information hub: home page",""),
         ("img","img/image10.png","SharePoint deployment",""),
         ("img","img/image11.png","SharePoint: project structure",""),
         ("img","img/image13.png","Automated reporting",""),
         ("img","img/image14.png","Model health dashboard",""),
         ("img","img/image15.png","Model health: detail",""),
         ("img","img/image16.png","Clash detection dashboard","Clash trend over time, live counts per discipline pair, and current totals by test."),
         ("img","img/image17.png","Issues dashboard",""),
         ("img","img/image18.png","ACC admin dashboard",""),
         ("img","img/image19.png","Resources dashboard",""),
         ("img","img/image20.png","Resources: allocation",""),
         ("img","img/image21.png","Resources: detail",""),
         ("img","img/image22.png","Team assessment",""),
         ("img","img/image23.png","Team assessment: breakdown",""),
         ("img","img/image24.png","Team assessment: detail","")]),

dict(slug="curtain-panels", title="Curtain Panel Suite", tag="Revit · facades · 4 tools", cats="revit",
  card="Four Revit tools that take a glass facade from design to finished drawings: creating the panels, scheduling them, producing a drawing of each type and annotating the set.",
  head="Four Revit tools for curtain wall panels, schedules and drawings.",
  stack=["C#", "Revit API", "adaptive families"],
  body=["Four Revit tools that take a curtain wall facade (a facade of glass and frame panels) from a design rule to fully annotated drawings.",
        "<strong>Panel Generator</strong> creates and edits curtain panels across the facade. <strong>Panel Scheduler</strong> builds and exports panel schedules. <strong>Panel Drawings</strong> creates a separate view for every panel type. <strong>Panel Tagger</strong> tags and dimensions the whole set automatically."],
  result="",
  media=[("img","img/image55.jpeg","Panel Generator",""),
         ("img","img/image56.jpeg","Panel Scheduler",""),
         ("img","img/image57.jpeg","Panel Drawings",""),
         ("img","img/image58.jpeg","Panel Tagger","")]),
]


FEATURES = {
'bim-batch': [
 'Seven tasks in one pass: Autodesk Model Checker, IFC export, NWC export for Navisworks, PDF and DWG export of sheets, a model health report and a change report',
 'Each model is opened once for all tasks and closed again without saving',
 'Four kinds of source: selected ACC models, an ACC folder, a local or network folder, or a fixed list of Revit files',
 'Folders are read again at every run, so models added later are included',
 'Works with every installed Revit from 2023 to 2027; each model opens in a version that can read it, and older models are upgraded in memory only, never saved',
 'Weekly runs through the Windows Task Scheduler, even while the program is closed',
 'Works with ACC in both directions: models are downloaded for the run, and the exported files and reports can be uploaded back',
 'Skips a model when its source, settings and results have not changed since the last successful run',
 'PDF of every sheet, of a sheet set saved in the model, or of sheets whose numbers match a pattern; one PDF per sheet or one per model',
 'Model health report per model: warnings, families, CAD imports, links, views, groups and rooms',
 'Change report: the elements added, deleted and changed since the last report',
 'A time limit per model: a model that hangs is closed and reported while the others carry on',
 'One output folder (a SharePoint library synced with OneDrive works), a history workbook for Excel and Power BI, and a Teams message after each run',
 'Three single-task versions from the same code, each with its own name and icon: Bulk Model Checker, IFC Bulk Export and NWC Bulk Export',
 'German and English interface; installs per user without admin rights'],
'aps-raumbuch': [
 'Revit add-in for Revit 2023 to 2027: one panel with three steps and a highlighted next action, in German and English',
 'Finds the room each piece of furniture and equipment stands in, also across linked models, and writes the room number and name onto it',
 'Creates one cropped floor plan per room, named by room number and name',
 'Exports the room book as Excel (area, volume and height as numeric values that can be summed and filtered), as a PDF with a cover and one page per room with its plan and furniture, and as an offline HTML dashboard',
 'Settings choose which room details go into the PDF, which furniture categories count, and how the room plans look',
 'Web app: Autodesk sign-in, with hubs, projects and folders from all Autodesk data regions (US, Europe, Australia) in one list',
 'Web app: 3D viewer with a floor plan beside it; selecting a room highlights its furniture and cuts the room out of the model',
 "Web app: rooms from the 3D model, from Autodesk's model data or from the 2D plans; furniture from the main model and every linked model in one coordinate system",
 'Furniture is matched to rooms by parameter, by position, or by the nearest room within 2 m; anything left over is listed separately',
 'Searchable room table grouped by floor, with area totals and furniture grouped by category and type',
 'IFC files open in the browser without any login; several files form one combined model, and nothing is uploaded',
 'In IFC mode, selecting a room shows it from above with its furniture',
 'Dashboard export: one offline HTML file with summary tiles, charts that act as filters, a room table with plan images and a CSV download'],
'clash-management': [
 'Groups clashes by the zone their clash point lies in, one group per zone, or adds the zone in front of each clash name',
 'Zones can be any 3D objects: masses, rooms, generic models or a separate zones model',
 'Uses the real zone shape, with a simple bounding box as a faster option for simple zones',
 'Where zones overlap, the smallest wins; clashes outside every zone go to a "No zone" group',
 "The zone name comes from the object's name or from any of its properties",
 'Saves the status, assignee, approval, description and comments of clashes to a file',
 'Loads them onto the same clashes in this or another Navisworks file, also from a Navisworks XML clash report',
 'Matches clashes by their unique ID first, then by the pair of clashing elements; a clash with two possible matches is left alone',
 'Clean up: moves clashes out of their groups, or removes the zone names again',
 'Every action applies to the selected clash tests and is a single undo step',
 'One add-in for Navisworks Manage 2023 to 2027, with its own ribbon tab, keyboard shortcuts and a per-user install'],
'clash-matrix': [
 'Clash rules instead of matrix cells: a rule says how two sets of elements are tested, and the most specific rule wins',
 'Each side of a rule can be everything, a discipline, a tag or a single clash group',
 'Test types: hard clash, conservative hard clash, clearance, duplicate and none, each with a tolerance and a severity',
 'Group priorities decide which side is responsible for fixing each clash',
 'Navisworks output: search sets and Clash Detective tests as XML files, ready to import',
 'Open-source output: IfcClash sets that run on IFC models and report results as BCF',
 'An IDS 1.0 file (buildingSMART) that checks the models contain the classes, codes and properties the groups rely on',
 'An Excel matrix for the BIM execution plan, which can be edited and imported again',
 'HTML report and CSV list of tests, optionally with clash counts per test and discipline pair',
 'Groups select by IFC class and type, property filters, classification codes and Revit categories',
 'Models are found by their ISO 19650 file names',
 'Local browser editor for the matrix, groups, rules and tests; imports classic matrix workbooks',
 'Tests can be merged or kept one per pair of groups'],
'speckle-llm': [
 'Answers questions about a selected element from its properties and any attached specification PDF, with page references',
 'Answers questions about the whole model, such as counts, totals and breakdowns per floor',
 'Keeps every element of the latest version of each model in a local SQLite database',
 'The language model only fills in a structured query plan; code checks and corrects it and runs it as a safe database query',
 'Each reply shows the exact query and result, and a link that opens exactly those elements in the Speckle viewer',
 'Suggests rules from specification PDFs; a person approves them before they run',
 'Checks every new model version and opens one pinned thread per failing rule, highlighting the elements in the viewer',
 'Replies "Resolved" when a later version fixes the problem',
 'Missing values are reported as missing, never invented, and page references are checked against the documents',
 'Runs on a local Llama model through Ollama, so model data and documents never leave the machine',
 'Works with both Speckle data formats (version 2 Revit parameters and version 3 properties)',
 'Reads native IFC files (IFC2X3, IFC4 and IFC4X3) locally, without a platform or an account',
 'Writes the findings of an IFC check as BCF 2.1 topics that other BIM tools can open',
 'Webhook server with signature checks and protection against duplicate retries; a command line for indexing, questions and checks; Docker setup with GPU support'],
'boq-builder': [
 'Unit, bill section, cost plan group, rate and description for each element type',
 'Built-in code lists: CSI MasterFormat 2018, RICS NRM2 and NRM1, UniFormat II and DIN 276; Uniclass 2015, OmniClass and Revit assembly code files are read as they are',
 "Suggestions from earlier projects, from codes already in the model, and from each type's name and materials, each with its reason",
 'Doors and windows can take their group from the wall or roof that hosts them; walls and floors from whether they are external or load-bearing',
 'Measures count, length, area, volume, perimeter and weight (from material density), with an optional line per material layer',
 'Filters by construction phase, design option and floor; counts linked models placed more than once',
 'Bill of quantities by trade and cost plan by building element, with cost per m² of gross floor area',
 'Additions on the running total: site overheads, overheads and profit, contingency and VAT; a waste percentage; extra items that are not in the model',
 'Exports to Excel, PDF and CSV, and to GAEB DA XML 3.3 (X83 tender, X82 priced estimate), checked against the official schemas',
 "Writes the cost codes back into the model's Assembly Code, so schedules and IFC exports carry them",
 'Settings and rates are saved in the model; price lists move between projects as Excel files',
 'Works in any Revit language; one panel for Revit 2022 to 2027'],
'interior-finishes': [
 'Choose wall, floor, skirting and ceiling finishes per room, in this model or a linked model',
 'Set finishes for many rooms at once; filter by floor, by search or by any room property; group rooms by name',
 'Draws finish walls along the room edges, a floor per room with cut-outs, skirting that stops at doors, and a ceiling at the room height',
 'Cuts door and window openings through the finish walls from the walls behind, linked or not',
 'Plan, preview, apply: every change is shown before anything is drawn',
 'A repeat run updates existing finishes in place, keeps manual edits, and does not restore skirting that was deleted',
 'A wall moved by up to 500 mm takes its finish wall with it, keeping the same element and its tags; walls are matched by the side that faces the room, so opposite walls of a narrow room are never mixed up',
 'Revit warnings during updates are handled and logged instead of popping up',
 "Height and floor offset can be set per room; lengths in the project's units",
 'Remove drawn finishes per room and surface; a count of what was drawn in each room',
 'Finish types and materials in a table or in Excel; new rows create new types',
 'Optional naming convention assembled from selectable parts',
 'One settings file holds the company standard and can be shared from a server; any template works',
 'No extra project parameters and no third-party libraries; Revit 2023 to 2027 from one codebase'],
'acc-integrations': [
 'Choose ACC and BIM 360 projects, folders and a destination; the latest version of every document is saved under its ACC name',
 'One dated folder per project and run, with a report and a list of every file and its ACC version',
 'Unchanged documents are linked to the previous backup instead of downloaded again',
 'Keeps the last few backups per project (5 by default) and never deletes anything after a run that had failures',
 'A run only becomes a backup once its file list is written; failed and cancelled runs are kept and labelled',
 'Include or leave out any folder; new folders follow the choice made for their parent folder',
 'Weekly schedule on any days and time, running from the Windows notification area and optionally starting with Windows',
 'Missed backups run at the next start; failed ones are retried after 15 minutes, 1 hour and 4 hours',
 'Secure sign-in (PKCE) with no secret key shipped in the program; an optional key is stored encrypted for the Windows user',
 '1 to 8 downloads at once, a test run that downloads nothing, and daily logs',
 'German and English interface'],
'family-validation': [
 'Checks a whole folder of Revit families without the user opening Revit: a launcher runs a hidden Revit',
 'File name against the naming convention, with a safe automatic fix of the category prefix',
 'Removes imported CAD drawings, keeps linked CAD files, and can also check families nested inside others',
 "Checks that each family's category matches its name",
 'Required family parameters: present, of the right kind, and optionally filled in',
 'File size warning and error limits',
 'Optional classification code check against DIN 276, Uniclass or a custom pattern',
 'Originals are copied aside before anything else; cleaned copies go to their own folder; originals are never changed',
 'Dry run that writes the full report without changing a file',
 'Excel report sorted by severity, with a log',
 'Visual rules editor: name patterns from blocks, refuses rules that would fail, keeps backups, and imports rule sets from colleagues',
 'Revit 2023 to 2027, German and English, no third-party libraries'],
'cloud-revisions': [
 'Lists every revision cloud in the open model',
 'For each cloud: ID, view and view type, the sheet it appears on, revision sequence, number, date, description, issue status, issued by and to, comment and mark',
 'Filters by revision, by clouds on sheets only, and by issued revisions only',
 'Formatted Excel workbook with a fixed header row and filters',
 'Offline HTML dashboard with summary tiles, filter buttons, linked charts and a searchable, sortable table',
 'Neither export needs Excel, online resources or internet access',
 'One panel on its own Revit tab, in German or English, with an explanation for every option',
 'Revit 2023 to 2027, no extra software needed'],
'revit-automation': [
 'Revit-Transmitter: prepares models for issue by detaching them with worksets kept or removed, purging unused elements and saving clean copies',
 'Worksets Manager: creates standard worksets from Excel or by classification, and puts every element in the right one',
 'Auto Joiner: joins or unjoins every overlapping element of the chosen categories in one go, so walls, floors and beams meet cleanly',
 'Transfer Types: copies types and families between many projects chosen from a folder tree'],
'bim-analytics': [
 'Model health dashboards from Autodesk Model Checker results across every project',
 'Clash detection dashboards: the trend per report date, a matrix of discipline pairs, and the clash tests',
 'Issue dashboards from BIM 360 and ACC: causes, companies, status and timelines',
 'ACC account administration: user load, products, companies, project sizes and model opening times',
 'Resourcing and team assessment dashboards',
 'Project information hubs on SharePoint with scheduled refresh',
 'Offline rebuild, BIM Project Health: 52 Power BI files decoded into one self-contained HTML page with a project picker on every tab, no Power BI needed, and no personal data'],
'revit-add-ins': [
 'Clash Assist: finds where pipes and ducts clash with structure and other MEP elements, also in linked models, and proposes a bypass for each clash with 45 or 90 degree fittings from the routing preferences, applied one clash at a time',
 'MEP Connect: connects two open pipe or duct ends with straight pieces and the fittings from the routing preferences, in line, with an offset, with a size change or to another level',
 'Value Harmonizer: compares parameter values with a reference list of allowed values and synonyms from Excel or CSV, proposes the allowed spelling with a confidence and a reason, and replaces the approved values; numbers must stay equal, so F30 never becomes F60',
 'Parameter Transfer: copies values to related elements by rules, such as the number and name of the room, space or area an element lies in, including rooms in linked models',
 'Component Catalog: groups walls, floors, ceilings, roofs, doors and windows by their attributes (layer build-up, thickness, fire rating, U-value), gives each combination a stable catalog code, writes it into the elements and exports the catalog to Excel and PDF',
 'Legend Builder: creates and updates legends of types, MEP systems, line styles, filled regions and materials from vector elements only, for the whole model, one view or each sheet',
 'Linked Callouts: draws the detail callouts, section marks and elevation marks of a linked Revit model in the host plans, with the detail and sheet numbers of the linked model',
 'Group Membership: writes the name of each element\'s group, nested groups included, into a shared parameter and adds a view filter, so elements inside and outside groups can be filtered, scheduled and edited in bulk',
 'Handover Cleanup: makes a clean copy of a model for handover from a reusable profile, removing working views, sheets and schedules that are not delivered, detaching links and imports, purging unused content and writing an HTML and Excel report; the original model is never changed',
 'WIP to Shared: a web app that copies published Revit cloud models from the WIP folders to the Shared folders of an Autodesk Docs project per discipline, optionally publishing them without links first; it never deletes, renames or moves files'],
'curtain-panels': [
 'Panel Generator: creates and edits curtain panels across the whole facade',
 'Panel Scheduler: builds and exports panel schedules',
 'Panel Drawings: creates a separate view for every panel type',
 'Panel Tagger: labels and dimensions the whole set automatically']}

# Plain explanations of the technical words used on the project pages. A page lists only the
# terms that appear in its own text, in this order.
GLOSSARY = [
 ("BIM", r"\bBIM\b", "Building Information Modelling: designing a building as a shared 3D model that also holds data about every part, instead of separate drawings."),
 ("Revit", r"\bRevit\b", "Autodesk's main software for designing buildings as BIM models. It is widely used by architects and engineers."),
 ("Navisworks", r"\bNavisworks\b", "Autodesk software that combines the models of all disciplines into one and checks them for clashes."),
 ("Add-in", r"\badd-ins?\b", "A small program that runs inside another program, here inside Revit or Navisworks, and adds new buttons and features to it."),
 ("Family", r"\bfamil(y|ies)\b", "A reusable Revit component, such as a door, a window, a chair or a light fitting."),
 ("Sheet", r"\bsheets?\b", "A drawing page in Revit, ready to print or send out."),
 ("Workset", r"\bworksets?\b", "A part of a shared Revit model that one team member can edit while others work on the rest."),
 ("Linked model", r"\blinked (architect's )?models?\b", "A model from another file, often from another team, shown inside the current model for reference but kept separate from it."),
 ("Schedule", r"\b(panel|Revit) schedules?\b|\bschedules keep\b", "A table in Revit that lists elements and their data, for example every door with its size."),
 ("Curtain wall", r"\bcurtain (wall|panel)s?\b", "A building facade made of glass and frame panels hung on the structure, as on most office towers."),
 ("Clash", r"\bclash(es)?\b", "A place where two parts of a building model collide, for example a pipe running through a beam."),
 ("MEP", r"\bMEP\b", "Mechanical, electrical and plumbing: the building services, such as pipes, ducts and cable trays."),
 ("Routing preferences", r"\brouting preferences\b", "The settings of a pipe or duct type that decide which fittings Revit uses at bends, junctions and changes of size."),
 ("Legend", r"\blegends?\b", "A Revit view that explains the symbols, line styles and materials used in a set of drawings."),
 ("Callout", r"\bcallouts?\b", "A marked area on a plan that refers to a more detailed drawing of that area, labelled with the detail and sheet number."),
 ("U-value", r"\bU-value\b", "A measure of how much heat passes through a wall, floor or roof. A lower value means better insulation."),
 ("Autodesk Docs", r"\bAutodesk Docs\b", "The document management part of Autodesk Construction Cloud, where models are kept in folders such as Work in Progress (WIP) and Shared."),
 ("ACC / BIM 360", r"\b(ACC|BIM 360|Autodesk Construction Cloud)\b", "Autodesk Construction Cloud, an online platform where project teams store and share models and documents. BIM 360 is the older version."),
 ("IFC", r"\bIFC\b", "An open file format for building models that any BIM software can read. It is maintained by buildingSMART."),
 ("NWC", r"\bNWC\b", "The file format Navisworks uses to bring in Revit models."),
 ("DWG", r"\bDWG\b", "The standard file format for CAD drawings."),
 ("Autodesk Model Checker", r"\bModel Checker\b", "A free Autodesk tool that checks Revit models against a list of rules and writes a report."),
 ("BCF", r"\bBCF\b", "An open format for passing model issues, such as clashes, between different BIM programs."),
 ("IDS", r"\bIDS\b", "An open format that lists the information a model must contain, so that it can be checked automatically."),
 ("ISO 19650", r"\bISO 19650\b", "The international standard for managing information on BIM projects, including how files are named."),
 ("Speckle", r"\bSpeckle\b", "An open platform for sharing and viewing 3D building models online."),
 ("Language model", r"\b(language model|LLM|Llama)\b", "An AI model that reads and writes text, such as the one behind ChatGPT. Llama is a freely available model that can run on a local computer."),
 ("GAEB", r"\bGAEB\b", "The German standard file format for construction tenders and cost estimates."),
 ("Power BI", r"\bPower BI\b", "Microsoft's software for interactive charts and dashboards."),
]

MEDIA = {'bim-batch': [('img', 'img/bim-batch-jobs.png', 'A weekly job', 'Models from ACC, the Revit version each one opens in, and the tasks to run. Sample data.'), ('img', 'img/bim-batch-tasks.png', 'Seven tasks, one pass', ''), ('img', 'img/bim-batch-pdf.png', 'PDF export of the sheets', ''), ('img', 'img/bim-batch-reports.png', 'Model health and change reports', ''), ('img', 'img/bim-batch-schedule.png', 'Output, history, Teams and the weekly schedule', ''), ('img', 'img/bim-batch-results.png', 'Results per model and task', 'Skipped models state why they were skipped; failures state what needs to be corrected.'), ('img', 'img/bim-batch-mark.png', 'The BIM Batch mark', 'A line cube with a green moon, on dark and light.'), ('img', 'img/bim-batch-editions.png', 'The edition icons', 'BIM Batch, Bulk Model Checker, IFC Bulk Export and NWC Bulk Export.'), ('img', 'img/bim-batch-edition-modelcheck.png', 'Bulk Model Checker edition', ''), ('img', 'img/bim-batch-edition-ifc.png', 'IFC Bulk Export edition', ''), ('img', 'img/bim-batch-edition-nwc.png', 'NWC Bulk Export edition', ''), ('img', 'img/image9.png', 'An earlier version: scheduled model checks', ''), ('img', 'img/image7.png', 'An earlier version: nightly exports', '')], 'aps-raumbuch': [('img', 'img/raumbuch-dashboard.jpg', 'The room book dashboard', 'One offline HTML file. Rendered from the real template with sample data.'), ('imgn', 'img/raumbuch-panel.png', 'The Revit add-in panel', 'Model status, the three steps, export formats and settings.'), ('img', 'img/raumbuch-excel.png', 'Excel export', 'Rooms with their furniture grouped under each room.'), ('img', 'img/raumbuch-pdf-room.png', 'PDF: one page per room', 'General data, the room plan and the furniture list.'), ('img', 'img/raumbuch-web-login.png', 'Web app: sign in or open IFC', 'Autodesk sign-in for ACC, or IFC files with no login.'), ('img', 'img/raumbuch-web-ifc.png', 'Web app: an IFC model', 'The model, the plan panel and the room table side by side.'), ('img', 'img/raumbuch-web-room.png', 'Web app: a selected room', 'Shown from above with its furniture.'), ('img', 'img/raumbuch-web-settings.png', 'Web app: settings', 'Which room parameters and furniture categories go into the exports.')], 'clash-management': [('img', 'img/clash-organizer-zones.png', 'Zones', ''), ('img', 'img/clash-organizer-transfer.png', 'Status transfer', ''), ('img', 'img/clash-organizer-report.png', 'A finished transfer', ''), ('img', 'img/clash-organizer-cleanup.png', 'Clean up', ''), ('img', 'img/clash-organizer-logo.png', 'The Clash Organizer mark', '')], 'clash-matrix': [('img', 'img/clash-matrix-editor.jpg', 'The matrix editor', ''), ('img', 'img/clash-matrix-tests.jpg', 'The clash tests a rule set produces', ''), ('img', 'img/clash-matrix-report.jpg', 'The HTML report', '')], 'speckle-llm': [('img', 'img/askbim-card.png', 'The AskBIM mark', 'On white, on the dark header band and as an icon.')], 'boq-builder': [('img', 'img/boq-builder-tabs.jpg', 'Set up, bill and cost plan', 'Shown with a sample model.'), ('img', 'img/boq-builder-suggest-export.jpg', 'Suggestions, measured quantities and export', ''), ('imgn', 'img/boq-builder-revit.png', 'Docked in Revit', 'DIN 276 suggestions with their checks on the Snowdon Towers sample.'), ('img', 'img/boq-builder-pdf.png', 'PDF bill summary', ''), ('img', 'img/boq-builder-pdf-division.png', 'PDF bill by division', ''), ('img', 'img/boq-builder-excel.png', 'Excel cost plan by element', ''), ('img', 'img/boq-builder-excel-division.png', 'Excel bill by division', ''), ('video', 'video/boq-builder-earlier.mp4', 'An earlier version', 'Generating a detailed bill of quantities in Excel.')], 'acc-integrations': [('img', 'img/acc-backup-projects.png', 'Projects and weekly schedule', 'Sample data.'), ('img', 'img/acc-backup-folders.png', 'Folder selection', ''), ('img', 'img/acc-backup-running.png', 'A backup running', ''), ('img', 'img/acc-backup-first-run.png', 'First start', ''), ('imgn', 'img/acc-backup-settings.png', 'Settings', '')], 'family-validation': [('img', 'img/family-validation-logo.png', 'The Family Validation mark', ''), ('img', 'img/family-validation-start.png', 'The launcher', ''), ('img', 'img/family-validation-launcher.png', 'A finished check', ''), ('img', 'img/family-validation-standards.png', 'The rules editor', ''), ('img', 'img/family-validation-standards-problem.png', 'The rules editor refusing an invalid rule', '')], 'cloud-revisions': [('img', 'img/cloud-revisions-dashboard.jpg', 'The revision cloud dashboard', ''), ('img', 'img/cloud-revisions-workbook.png', 'The Excel workbook', ''), ('imgn', 'img/cloud-revisions-panel.png', 'The docked panel', ''), ('img', 'img/cloud-revisions-logo.png', 'The Cloud Revisions mark', '')]}
for _p in P:
    if _p['slug'] in MEDIA: _p['media'] = MEDIA[_p['slug']]
    if _p['slug'] == 'bim-analytics': _p['media'] = [('img', 'img/bimperf-overview.jpg', 'Offline rebuild: overview', 'Client project names are blurred.'), ('img', 'img/bimperf-model-health-summary.jpg', 'Offline rebuild: model health', ''), ('img', 'img/bimperf-clash-detection.jpg', 'Offline rebuild: clash detection', '')] + _p['media']
    _p['features'] = FEATURES.get(_p['slug'], [])


# ---------------------------------------------------------------- notes
# Short dated write-ups in my own voice. A string starting with "## " is a heading, anything else a paragraph.
# `related` lists project slugs shown under the note.
# The notes are not published (removed from the site on 2026-11-15: portfolio items only).
# The text is kept here; set PUBLISH_NOTES to True to bring the section, pages and feed back.
PUBLISH_NOTES = False
NOTES = [
dict(slug="rules-for-ai-on-bim-data", date="2026-11-11",
  title="Six rules for applying language models to BIM data",
  lead="Six rules derived from building an assistant that answers questions about building models. Most of them limit what the model is permitted to do.",
  related=["speckle-llm"],
  body=[
   "Demonstrations of AI on BIM data tend to follow the same pattern: a question is typed, an answer appears, and the answer is accepted. The more important question is rarely asked: how would anyone know if the answer were wrong?",
   "On a live project that is the question that matters. An incorrect door count can enter a tender, and an incorrect fire rating can enter a report that someone signs. When I rebuilt AskBIM in 2026, three years after first connecting Speckle to a language model, I set out the rules it had to follow. I now apply the same rules to every project of this kind.",
   "## 1. The model does not perform calculations",
   "Counting, summing and comparing are done by code. A language model asked to count doors produces an estimate of a number that a query can return exactly.",
   "## 2. The model does not write the query",
   "The model completes a structured query plan that may only use field names present in the data. Code validates the plan, corrects it where possible and executes it. The model decides what to ask for; it does not decide how the data is retrieved.",
   "## 3. Every answer shows its working",
   "Each reply includes the exact query, the result it returned and a link that displays the relevant elements in the model. An answer can therefore be verified without relying on its author or on the model.",
   "## 4. Missing data is reported, not supplied",
   "If a door has no fire rating, the answer states that the value is missing. Language models tend to supply a plausible value when one is absent, so this rule is enforced in code.",
   "## 5. Nothing takes effect without approval",
   "AskBIM can read a specification and propose rules against which the model is checked. Those rules remain inactive until a person approves them. The same applies to any other AI-generated suggestion in my tools.",
   "## 6. Project data remains on the machine",
   "AskBIM runs on a local Llama model through Ollama, so model data and project documents do not leave the machine. On many projects this determines whether such a tool may be used at all.",
   "## The role left for the model",
   "The remaining role is narrow and well suited to a language model: translating a question in plain language into a query plan, and translating a result into a sentence.",
   "The conclusion I reached in 2023 still holds. The language model was never the difficult part; obtaining clean, structured data from the design tools is.",
  ]),
dict(slug="running-with-nobody-watching", date="2026-11-11",
  title="Seven requirements for unattended BIM automation",
  lead="Seven requirements I treat as a checklist before a tool is allowed to run on a schedule, each drawn from a tool that had to run overnight.",
  related=["bim-batch", "acc-integrations", "family-validation"],
  body=[
   "Building a tool that works under observation is the simpler half of the task. The harder half is the night on which the network connection drops, one model stops responding, and nobody reviews the result for two days.",
   "The following seven requirements are in place before any of my tools runs on a schedule.",
   "## 1. It recognises when no work is needed",
   "BIM Batch skips a model when its source, settings and results are unchanged since the last successful run. ACC Backup links an unchanged document to the previous backup instead of downloading it again. A repeat run should cost a fraction of the first.",
   "## 2. One faulty input does not stop the run",
   "Every model in BIM Batch has a time limit. A model that stops responding is closed and reported, and the remaining models continue.",
   "## 3. It does not alter what it reads",
   "BIM Batch opens each model once, runs every task and closes it without saving; older models are upgraded in memory only. Family Validation copies each original aside before any other step, and skips the family if that copy fails.",
   "## 4. An incomplete result cannot be mistaken for a complete one",
   "In ACC Backup a run counts as a backup only once its complete file list has been written. A crash or power failure leaves a folder that is labelled as failed.",
   "## 5. It retries automatically and is cautious after a failure",
   "A missed backup runs at the next start. A failed backup is retried after 15 minutes, 1 hour and 4 hours. After any run with failures, no earlier backup is deleted.",
   "## 6. It leaves a record that others can read",
   "Results are written to a single output folder, with a history workbook and a Teams message after each run. Skipped models state why they were skipped, and failures state what needs to be corrected. The person reading the record was usually not present when the run took place.",
   "## 7. It can be rehearsed",
   "A dry run writes the full report without changing a file, and a test run downloads nothing. A schedule is easier to trust once its effect has been previewed.",
   "None of these measures is technically demanding. Together they allow a team to rely on a tool without supervising it.",
  ]),
]

def nice_date(iso):
    y, m, d = iso.split("-")
    return f"{int(d)} {['January','February','March','April','May','June','July','August','September','October','November','December'][int(m)-1]} {y}"

# Where I've worked: (when, employer, place, role, summary)
JOBS = [
 ("2026 to now", "Sweco", "Munich", "BIM &amp; AI Solutions Architect", "Work on the department's AI roadmap: scoping the automation portfolio, planning the Microsoft Copilot Studio rollout and setting delivery milestones with leadership. Development of Revit tools and LLM agents through to internal release."),
 ("2025 to 2026", "Sweco", "Munich", "BIM &amp; AI Specialist (working student)", "Revit add-ins, LLM agents that search technical documentation, Power Automate and Power Apps for project workflows, and Power BI dashboards that show coordination status."),
 ("2024 to 2025", "Obermeyer", "Munich", "BIM Software Developer (working student)", "Scripts that automate model-checking rules in Desite MD, Power Automate flows that sort and name SharePoint files, and Power BI dashboards on model quality."),
 ("2023 to 2024", "Dewan Architects + Engineers", "Dubai, remote", "BIM Software Developer &amp; Data Analyst", "BIM software and data analysis for coordination, model quality and project reporting."),
 ("2022 to 2024", "Freelance", "Remote", "BIM Software Developer &amp; Data Analyst", "18 client projects: Revit automation, Dynamo scripts and Python data pipelines."),
 ("2023", "Solid Construction", "Cairo", "BIM Software Developer", "Revit add-ins and Dynamo scripts for structural modelling, quantities and finishes."),
 ("2021 to 2023", "Pinnacle Misr", "Cairo", "BIM Software Developer / Coordinator", "Revit plugins and Dynamo workflows on large projects, including the El Alamein Iconic Tower and Kitoko Ministerial City."),
 ("2020 to 2021", "X-Dimension", "Cairo", "BIM Architect", "BIM standards and templates, Dynamo scripts, and Scan-to-BIM (producing models of existing buildings from laser scans)."),
]

# Not shown on the site since 2026-11-15 (portfolio items only): WAYS, CAPS and PILLARS are kept for reference.
# How I build: principles drawn from the projects above.
WAYS = [
 ("People stay in control", "Every action is a single undo step, a dry run is available before anything changes, and anything proposed by AI is approved by a person."),
 ("Reliability first", "Tools are built to run overnight, to retry when the network drops, and never to leave a partial result that appears complete."),
 ("Data stays where it belongs", "AI models run locally where data is sensitive, IFC files are read in the browser and not uploaded, and no credentials are embedded in a program."),
 ("Open standards", "IFC, IDS and BCF are used wherever they fit, to avoid dependence on a single vendor."),
]

CAPS = [
 ("AEC development","Add-ins and scripts inside the tools designers already use.",
  "Revit API (2022 to 2027) · Navisworks API · Autodesk Model Checker · Dynamo · Grasshopper · RhinoCommon · pyRevit · Desite MD"),
 ("Cloud &amp; interoperability","Getting model data out of one platform and into another, with open standards where possible.",
  "Autodesk Platform Services (Viewer, Model Derivative, Data Management, AEC Data Model) · ACC · BIM 360 · Speckle · IFC / IfcOpenShell / web-ifc · IDS · BCF"),
 ("AI &amp; agents","Language models on top of BIM data, with the numbers computed by code rather than guessed.",
  "Model Context Protocol · Claude API · local LLMs (Ollama, Llama) · constrained query planning · multi-agent orchestration · Azure OpenAI · LLM evaluation"),
 ("Geospatial","Graduate training at TUM in GIS, spatial data mining and remote sensing.",
  "Spatial data mining · distributed GIS &amp; cloud computing · geospatial data harmonisation · photogrammetry &amp; remote sensing · mobile laser scanning · earth-observation data science"),
 ("Software","Desktop, web and back-end work, tested and built for every supported Revit version.",
  "C# .NET (Framework 4.8, .NET 8, .NET 10; WPF / MVVM) · Python · React · Vite · FastAPI · Node.js · GraphQL · SQL · SQLite · xUnit · pytest · Pydantic"),
 ("Data &amp; BI","Dashboards and flows that make project data visible to people who never open the model.",
  "Power BI · Power Automate · Power Apps · SharePoint · pandas · machine learning"),
]

# What I do: (title, plain description, CAPS indices whose tools it lists, project categories it links to)
PILLARS = [
 ("Revit &amp; Navisworks tools", "Add-ins and batch tools that automate repetitive model work: checks, exports, quantities and clash management.", [0], ["revit", "clash"]),
 ("Cloud &amp; data integration", "Moving model data between platforms and into dashboards for people who do not work in the model.", [1, 5], ["cloud", "data"]),
 ("AI on BIM data", "Language models that answer questions about a building model, with every figure computed by code and open to verification.", [2], ["ai"]),
]

CSS = """
/* Modern professional: monochrome zinc neutrals, near-black and white, Inter. No colour accent except the green status dot. Dark navy header and hero in both modes;
   in dark mode the page body is a step lighter than the header. */
:root{--bg:#ffffff;--bg-alt:#fafafa;--card:#ffffff;--line:#e4e4e7;--line-strong:#d4d4d8;
--fg:#18181b;--fg-soft:#52525b;--fg-faint:#71717a;
--accent:#18181b;--accent-2:#52525b;--accent-hi:#e4e4e7;--on-accent:#ffffff;--accent-soft:#f4f4f5;--warm:#18181b;
--ink:#09090b;--ink-2:#18181b;--on-ink:#fafafa;--ink-soft:#a1a1aa;--ink-line:rgba(161,161,170,.16);
--charcoal:var(--ink);--on-charcoal:var(--on-ink);
--shadow:0 1px 2px rgba(9,9,11,.04),0 1px 3px rgba(9,9,11,.06);
--shadow-hi:0 12px 32px -12px rgba(9,9,11,.18),0 2px 6px rgba(9,9,11,.05);
--r:12px;--r-sm:8px;
--sans:"Inter",ui-sans-serif,system-ui,-apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;
--maxw:1120px;--read:760px}
:root[data-theme="dark"]{--bg:#18181b;--bg-alt:#111113;--card:#27272a;--line:#3f3f46;--line-strong:#52525b;
--fg:#f4f4f5;--fg-soft:#d4d4d8;--fg-faint:#a1a1aa;
--accent:#fafafa;--accent-2:#a1a1aa;--accent-hi:#e4e4e7;--on-accent:#18181b;--accent-soft:rgba(255,255,255,.06);--warm:#fafafa;
--shadow:0 1px 2px rgba(0,0,0,.3);--shadow-hi:0 16px 36px -14px rgba(0,0,0,.7)}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%;scroll-behavior:smooth;scroll-padding-top:76px}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}*{transition:none!important}}
body{margin:0;background:var(--bg);color:var(--fg);font-family:var(--sans);font-size:16.5px;
line-height:1.65;-webkit-font-smoothing:antialiased;font-feature-settings:"cv11","ss01"}
::selection{background:#d4d4d8;color:#09090b}
.wrap{max-width:var(--maxw);margin:0 auto;padding:0 24px}
.read{max-width:var(--read)}
a{color:var(--accent);text-decoration:none;text-underline-offset:3px}a:hover{text-decoration:underline}
:focus-visible{outline:2px solid var(--accent-2);outline-offset:3px;border-radius:6px}
.skip{position:absolute;left:-999px;top:8px;background:var(--card);padding:8px 12px;border-radius:var(--r-sm);z-index:30}
.skip:focus{left:12px}
/* dark surfaces: navy with a soft blue glow */
.band,.contact{background-color:var(--ink);
background-image:radial-gradient(900px 420px at 85% -10%,rgba(255,255,255,.07),transparent 60%)}
/* nav */
.nav{position:sticky;top:0;z-index:20;background:rgba(9,9,11,.82);-webkit-backdrop-filter:saturate(1.6) blur(14px);
backdrop-filter:saturate(1.6) blur(14px);color:var(--on-ink);border-bottom:1px solid var(--ink-line)}
.nav .wrap{display:flex;align-items:center;gap:18px;height:64px}
.brand{display:flex;align-items:center;gap:11px;color:var(--on-ink);font-weight:600;letter-spacing:-.01em;margin-right:auto;font-size:15.5px}
.brand:hover{text-decoration:none}
.brand i{width:32px;height:32px;flex:none;border-radius:9px;display:grid;place-items:center;font-style:normal;
font-size:13px;font-weight:700;letter-spacing:-.02em;color:#09090b;background:#fafafa;
box-shadow:inset 0 -1px 0 rgba(0,0,0,.12)}
.nav nav{display:flex;gap:2px}
.nav nav a{color:#d4d4d8;font-size:14.5px;font-weight:500;padding:7px 12px;border-radius:var(--r-sm);transition:color .15s,background-color .15s}
.nav nav a:hover{color:#fff;background:rgba(255,255,255,.07);text-decoration:none}
#tt{width:36px;height:36px;border:1px solid rgba(161,161,170,.25);background:transparent;color:#d4d4d8;border-radius:var(--r-sm);
cursor:pointer;font-size:15px;line-height:1;display:grid;place-items:center;flex:none;transition:color .15s,border-color .15s}
#tt:hover{color:#fff;border-color:rgba(161,161,170,.5)}
@media(max-width:640px){.wrap{padding:0 16px}.brand span{display:none}.nav .wrap{gap:4px}.nav nav a{padding:6px 7px;font-size:13.5px}.nav nav a.hide-sm{display:none}}
/* hero and project headers */
.band{color:var(--on-ink);position:relative}
.band a{color:var(--accent-hi)}
.hero{padding:88px 0 64px}
.hero .hello{display:inline-flex;align-items:center;gap:8px;font-size:13.5px;font-weight:500;color:#e4e4e7;
background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.12);padding:5px 12px;border-radius:999px;margin:0 0 20px}
.hero .hello b{width:7px;height:7px;border-radius:50%;background:#22c55e;box-shadow:0 0 0 3px rgba(34,197,94,.22)}
.hero .role{color:var(--ink-soft)}
.hero .sub{color:#d4d4d8}
.hero .now{background:rgba(255,255,255,.04);border-color:rgba(161,161,170,.2);color:#e4e4e7}
.hero .btn{background:rgba(255,255,255,.04);color:var(--on-ink);border-color:rgba(161,161,170,.28)}
.hero .btn:hover{border-color:rgba(161,161,170,.55);background:rgba(255,255,255,.08);color:#fff}
.hero .btn.primary{background:#fafafa;border-color:#fafafa;color:#09090b}
.hero .btn.primary:hover{background:#e4e4e7;border-color:#e4e4e7;color:#09090b}
.hero .photo{box-shadow:0 0 0 1px rgba(161,161,170,.25),0 0 0 8px rgba(255,255,255,.03),0 24px 60px -24px rgba(0,0,0,.8)}
.band .crumb{color:var(--ink-soft)}.band .crumb:hover{color:#fff}
.band .phead{padding:20px 0 52px}
.band .phead .subtitle{color:#e4e4e7}
.band .tag{background:rgba(255,255,255,.06);border-color:rgba(255,255,255,.14);color:#e4e4e7}
.band .chips li{background:rgba(255,255,255,.05);border-color:rgba(161,161,170,.22);color:#e4e4e7}
.hero .grid{display:grid;grid-template-columns:1fr auto;gap:64px;align-items:center}
.photo{width:220px;height:220px;border-radius:50%;object-fit:cover;display:block;background:#fff}
.hello{font-size:16px;color:var(--warm);margin:0 0 6px;font-weight:500}
h1{font-size:clamp(38px,6vw,60px);line-height:1.05;margin:0 0 12px;letter-spacing:-.035em;font-weight:700}
.role{font-size:clamp(15px,2vw,17px);font-weight:500;margin:0 0 26px}
.lede{font-size:clamp(20px,2.6vw,24px);line-height:1.4;max-width:32ch;margin:0 0 16px;font-weight:600;letter-spacing:-.02em}
.sub{color:var(--fg-soft);max-width:60ch;margin:0 0 26px}
.now{display:inline-flex;align-items:center;gap:10px;font-size:14px;color:var(--fg-soft);background:var(--card);
border:1px solid var(--line);border-radius:999px;padding:6px 14px 6px 12px;margin:0 0 30px}
.now b{width:8px;height:8px;border-radius:50%;background:#22c55e;box-shadow:0 0 0 3px rgba(34,197,94,.2)}
.links{display:flex;flex-wrap:wrap;gap:10px}
.btn{display:inline-flex;align-items:center;padding:10px 18px;border:1px solid var(--line-strong);border-radius:var(--r-sm);font-size:15px;
color:var(--fg);background:var(--card);transition:background-color .15s,border-color .15s,color .15s,box-shadow .15s;font-weight:500}
.btn:hover{border-color:var(--fg-faint);text-decoration:none}
.btn.primary{background:var(--accent);border-color:var(--accent);color:var(--on-accent);box-shadow:none}
.btn.primary:hover{opacity:.88;color:var(--on-accent)}
/* stats */
.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin:64px 0 0}
.stat{padding:18px 20px;border:1px solid rgba(161,161,170,.16);border-radius:var(--r);background:rgba(255,255,255,.03)}
.stat b{display:block;font-size:30px;font-weight:700;letter-spacing:-.03em;line-height:1.15;color:#fff;font-variant-numeric:tabular-nums}
.stat span{font-size:13.5px;color:var(--ink-soft)}
@media(max-width:760px){.hero{padding:52px 0 48px}.hero .grid{grid-template-columns:1fr;gap:28px}
.photo{width:120px;height:120px;order:-1}.stats{grid-template-columns:repeat(2,1fr);margin-top:44px}}
/* sections */
section{padding:96px 0}
section+section{border-top:1px solid var(--line)}
#services,#notes,#experience{background:var(--bg-alt)}
.sec-head{margin:0 0 40px;max-width:var(--read)}
.eyebrow{font-size:13px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:var(--fg-faint);margin:0 0 10px}
h2{font-size:clamp(28px,3.6vw,38px);line-height:1.15;letter-spacing:-.03em;margin:0 0 12px;font-weight:700;color:var(--fg)}
.sec-head p{color:var(--fg-soft);margin:0 0 10px}
.hint{font-size:14.5px;color:var(--fg-faint)}
/* filters + cards */
.filters{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 28px}
.filters button{font:inherit;font-size:14px;font-weight:500;padding:6px 14px;border-radius:999px;border:1px solid var(--line);
background:var(--card);color:var(--fg-soft);cursor:pointer;transition:border-color .15s,color .15s,background-color .15s}
.filters button:hover{border-color:var(--line-strong);color:var(--fg)}
.filters button[aria-pressed="true"]{background:var(--fg);border-color:var(--fg);color:var(--bg)}
.filters button small{opacity:.55;margin-left:4px;font-size:12.5px;font-variant-numeric:tabular-nums}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(310px,1fr));gap:24px}
.card{display:flex;flex-direction:column;border:1px solid var(--line);border-radius:var(--r);overflow:hidden;
background:var(--card);color:var(--fg);transition:transform .2s ease-out,box-shadow .2s ease-out,border-color .2s;box-shadow:var(--shadow)}
.card[hidden]{display:none}
.card:hover{border-color:var(--line-strong);transform:translateY(-4px);text-decoration:none;box-shadow:var(--shadow-hi)}
.card .thumb{aspect-ratio:16/9;background:var(--bg-alt);overflow:hidden;border-bottom:1px solid var(--line)}
.card .thumb img{width:100%;height:100%;object-fit:cover;object-position:top;display:block;transition:transform .4s ease-out}
.card:hover .thumb img{transform:scale(1.03)}
.glyph{width:100%;height:100%;display:flex;flex-direction:column;justify-content:flex-end;padding:20px 22px;
background:linear-gradient(135deg,#18181b,#3f3f46)}
.glyph b{font-size:24px;line-height:1.15;letter-spacing:-.02em;color:#fff;font-weight:700}
.glyph small{font-size:12.5px;color:#d4d4d8;margin-top:4px}
.card .cbody{padding:20px 22px 22px;display:flex;flex-direction:column;flex:1}
.card h3{font-size:19px;margin:0 0 6px;letter-spacing:-.02em;font-weight:650}
.tag{font-size:12px;font-weight:500;color:var(--fg-soft);background:var(--accent-soft);border:1px solid var(--line);
padding:3px 10px;border-radius:999px;display:inline-block;margin-bottom:12px;align-self:flex-start}
.card p{margin:0;font-size:15px;color:var(--fg-soft);line-height:1.6}
.more{font-size:14px;font-weight:600;color:var(--accent);margin-top:auto;padding-top:18px}
.card:hover .more{text-decoration:underline}
/* timeline */
.timeline{list-style:none;margin:0;padding:0;max-width:860px}
.timeline li{display:grid;grid-template-columns:120px 1fr;gap:28px;position:relative;padding:0 0 36px}
.timeline li:last-child{padding-bottom:0}
.timeline li::before{content:"";position:absolute;left:143px;top:12px;bottom:-12px;width:2px;background:var(--line)}
.timeline li:last-child::before{display:none}
.timeline .when{font-size:13.5px;font-weight:500;color:var(--fg-faint);padding-top:3px;text-align:right;font-variant-numeric:tabular-nums}
.timeline .job{position:relative;padding-left:22px}
.timeline .job::before{content:"";position:absolute;left:-12px;top:7px;width:12px;height:12px;border-radius:50%;
background:var(--bg);border:2px solid var(--line-strong)}
.timeline li:first-child .job::before{background:var(--accent);border-color:var(--accent);box-shadow:0 0 0 4px var(--accent-soft)}
.timeline h3{font-size:18px;margin:0;font-weight:650;letter-spacing:-.015em}
.timeline h3 small{font-size:14px;font-weight:400;color:var(--fg-faint)}
.timeline .jrole{font-size:15px;color:var(--fg);margin:2px 0 6px;font-weight:500}
.timeline p{margin:0 0 6px;font-size:15.5px;color:var(--fg-soft);line-height:1.6}
.jproj{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px!important}
.jproj a{font-size:13px;padding:3px 10px;border-radius:999px;background:var(--accent-soft);color:var(--fg)}
@media(max-width:640px){.timeline li{grid-template-columns:1fr;gap:4px;padding-left:24px}
.timeline li::before{left:5px;top:14px}.timeline .when{text-align:left}
.timeline .job{padding-left:0}.timeline .job::before{left:-24px;top:-22px}}
/* ways */
.ways{display:grid;grid-template-columns:repeat(4,1fr);gap:20px}
@media(max-width:980px){.ways{grid-template-columns:repeat(2,1fr)}}@media(max-width:560px){.ways{grid-template-columns:1fr}}
.way{padding:24px;border:1px solid var(--line);border-radius:var(--r);background:var(--card);box-shadow:var(--shadow)}
.way span{display:grid;place-items:center;width:32px;height:32px;border-radius:9px;background:var(--accent-soft);border:1px solid var(--line);
color:var(--fg);font-size:13px;font-weight:700;font-variant-numeric:tabular-nums}
.way h3{font-size:17px;margin:16px 0 6px;font-weight:650;letter-spacing:-.015em}
.way p{margin:0;font-size:15px;color:var(--fg-soft);line-height:1.6}
/* skills */
.caps{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:20px}
.cap{padding:22px 24px;border:1px solid var(--line);border-radius:var(--r);background:var(--card)}
.cap h3{font-size:17px;margin:0 0 4px;font-weight:650;letter-spacing:-.01em}
.cap p{margin:0 0 12px;font-size:15px;color:var(--fg-soft);line-height:1.6}
.cap small{display:block;font-size:13.5px;line-height:1.75;color:var(--fg-faint);padding-top:12px;border-top:1px solid var(--line)}
/* about */
.about{display:grid;grid-template-columns:1.55fr 1fr;gap:56px}
.about p{margin:0 0 16px;color:var(--fg-soft);max-width:64ch}.about p strong{color:var(--fg);font-weight:600}
.edu{background:var(--card);border:1px solid var(--line);border-radius:var(--r);padding:24px 24px 8px;align-self:start;box-shadow:var(--shadow)}
.edu h3{font-size:13px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:var(--fg-faint);margin:0 0 18px}
.edu div{margin-bottom:18px}.edu b{display:block;font-size:15.5px;font-weight:600}
.edu span{display:block;font-size:14.5px;color:var(--fg-soft)}
.edu em{display:block;font-size:13px;color:var(--fg-faint);font-style:normal;margin-top:2px}
@media(max-width:760px){.about{grid-template-columns:1fr;gap:28px}}
/* contact */
#contact{border-top:0;padding-bottom:72px}
.contact{border-radius:20px;padding:56px 52px;margin:0 0 8px;color:var(--on-ink);border:1px solid rgba(161,161,170,.12)}
.contact h2{margin-bottom:22px;color:#fff}
.contact .eyebrow{color:#a1a1aa}
.contact p{color:#d4d4d8;max-width:60ch;margin:0 0 26px}
.contact .btn{background:rgba(255,255,255,.04);color:var(--on-ink);border-color:rgba(161,161,170,.28)}
.contact .btn:hover{border-color:rgba(161,161,170,.55);background:rgba(255,255,255,.08);color:#fff}
.contact .btn.primary{background:#fafafa;border-color:#fafafa;color:#09090b}
.contact .btn.primary:hover{background:#e4e4e7;color:#09090b}
@media(max-width:640px){.contact{padding:32px 24px}}
footer{padding:24px 0 30px;font-size:13.5px;color:var(--ink-soft);background:var(--ink)}
footer .wrap{display:flex;flex-wrap:wrap;gap:6px 18px;justify-content:space-between}
/* project page */
.crumb{display:inline-block;font-size:14px;font-weight:500;margin:36px 0 0;color:var(--fg-soft)}
.crumb:hover{color:var(--accent)}
.phead{padding:22px 0 36px}
.phead h1{margin-bottom:12px;text-wrap:balance}
.phead .subtitle{font-size:clamp(19px,2.6vw,22px);line-height:1.45;color:var(--fg);margin:0 0 24px;font-weight:500;letter-spacing:-.015em}
.chips{display:flex;flex-wrap:wrap;gap:6px;margin:0;padding:0;list-style:none}
.chips li{font-size:13px;font-weight:500;color:var(--fg-soft);background:var(--card);border:1px solid var(--line);border-radius:999px;padding:3px 11px}
.pbody{padding-top:0;padding-bottom:0}
section:has(.pbody){padding:64px 0 80px}
.pbody h2{font-size:23px;margin:44px 0 12px;letter-spacing:-.02em}.pbody h2:first-child{margin-top:0}
.problem{font-size:19px;line-height:1.6;color:var(--fg);margin:0}
.pbody p{color:var(--fg-soft);margin:0 0 14px}
.pbody p strong{color:var(--fg);font-weight:600}
.result{margin:24px 0 8px;padding:20px 22px;background:var(--accent-soft);border:1px solid var(--line);
border-radius:var(--r);font-size:16px;color:var(--fg)}
.result span,.plain span{display:block;font-size:13px;font-weight:600;color:var(--fg-faint);letter-spacing:.06em;text-transform:uppercase;margin-bottom:6px}
.features{list-style:none;margin:8px 0 4px;padding:0;display:grid;grid-template-columns:1fr;gap:10px}
.features li{position:relative;padding:0 0 0 30px;color:var(--fg);font-size:15.5px;line-height:1.55}
.features li::before{content:"";position:absolute;left:0;top:2px;width:20px;height:20px;border-radius:50%;background:var(--accent-soft) center/12px no-repeat
url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 12 12'%3E%3Cpath d='M2.5 6.2 5 8.5l4.5-5' fill='none' stroke='%2371717a' stroke-width='1.8' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E")}
.plain{margin:0 0 36px;padding:20px 22px;background:var(--bg-alt);border:1px solid var(--line);border-radius:var(--r)}
.plain p{margin:0;font-size:17px;line-height:1.65}
.gloss{display:grid;grid-template-columns:1fr;gap:0;margin:8px 0 0;border:1px solid var(--line);border-radius:var(--r);background:var(--card);overflow:hidden}
.gloss div{padding:14px 18px;border-top:1px solid var(--line)}.gloss div:first-child{border-top:0}
.gloss dt{font-size:15px;font-weight:600;color:var(--fg)}
.gloss dd{margin:3px 0 0;color:var(--fg-soft);font-size:15px;line-height:1.55}
.pnote{margin-top:18px;font-size:14.5px;color:var(--fg-faint)}
.gallery{display:grid;gap:48px}
figure{margin:0}
figure video,figure img{width:100%;border:1px solid var(--line);border-radius:var(--r);display:block;background:var(--bg-alt);box-shadow:var(--shadow)}
figure.narrow img{width:auto;max-width:min(100%,380px)}
figure a{display:block;cursor:zoom-in}
figcaption{margin-top:12px}
figcaption b{display:block;font-size:15.5px;font-weight:600;margin-bottom:2px}
figcaption span{font-size:14.5px;color:var(--fg-soft);line-height:1.55}
.pn{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.pn a{display:block;background:var(--card);border:1px solid var(--line);border-radius:var(--r);padding:18px 20px;color:var(--fg);transition:border-color .15s,box-shadow .15s}
.pn a:hover{border-color:var(--line-strong);box-shadow:var(--shadow-hi);text-decoration:none}
.pn small{display:block;font-size:13px;font-weight:500;color:var(--fg-faint)}
.pn b{font-size:17px;font-weight:650}
.pn .next{text-align:right}
@media(max-width:560px){.pn{grid-template-columns:1fr}.pn .next{text-align:left}}
/* nav call to action */
.nav nav a.cta{background:#fafafa;color:#09090b;margin-left:6px;font-weight:600}
.nav nav a.cta:hover{background:#e4e4e7;color:#09090b}
/* what I do */
.pillars{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
.pillar{display:flex;flex-direction:column;padding:26px 26px 22px;border:1px solid var(--line);border-radius:var(--r);background:var(--card);box-shadow:var(--shadow)}
.pillar .num{font-size:13px;font-weight:600;color:var(--fg-faint);font-variant-numeric:tabular-nums}
.pillar h3{font-size:20px;letter-spacing:-.02em;font-weight:650;margin:10px 0 8px}
.pillar p{margin:0 0 16px;font-size:15px;color:var(--fg-soft);line-height:1.6}
.pillar ul{list-style:none;margin:0 0 18px;padding:0;display:flex;flex-wrap:wrap;gap:6px}
.pillar li{font-size:12.5px;font-weight:500;color:var(--fg-soft);background:var(--accent-soft);border:1px solid var(--line);border-radius:999px;padding:2px 10px}
.pillar .see{margin-top:auto;padding-top:16px;border-top:1px solid var(--line);font-size:14px;color:var(--fg-faint)}
.pillar .see a{color:var(--fg);font-weight:500}
.also{display:grid;grid-template-columns:auto 1fr;gap:6px 20px;margin:28px 0 0;padding:18px 22px;border:1px dashed var(--line-strong);border-radius:var(--r);font-size:14.5px}
.also dt{font-weight:600;color:var(--fg)}.also dd{margin:0;color:var(--fg-soft)}
@media(max-width:900px){.pillars{grid-template-columns:1fr}}
@media(max-width:560px){.also{grid-template-columns:1fr}.also dd{margin-bottom:8px}}
/* selected work: large horizontal cards */
.featured{display:grid;gap:24px;margin:0 0 72px}
.card.feat{display:grid;grid-template-columns:1.25fr 1fr}
.card.feat .thumb{aspect-ratio:auto;min-height:300px;border-bottom:0;border-right:1px solid var(--line)}
.card.feat .cbody{padding:30px 32px}
.card.feat h3{font-size:26px;margin-bottom:8px}
.card.feat p{font-size:16px}
.card.feat .hl{margin-top:16px;padding:12px 14px;border-radius:var(--r-sm);background:var(--accent-soft);border:1px solid var(--line);font-size:14px;color:var(--fg-soft);line-height:1.55}
.card.feat .hl strong{color:var(--fg)}
@media(max-width:860px){.card.feat{grid-template-columns:1fr}.card.feat .thumb{aspect-ratio:16/9;min-height:0;border-right:0;border-bottom:1px solid var(--line)}.card.feat .cbody{padding:22px}}
.sub-head{display:flex;flex-wrap:wrap;align-items:baseline;justify-content:space-between;gap:12px;margin:0 0 18px}
.sub-head h3{font-size:22px;letter-spacing:-.02em;margin:0;font-weight:650}
.cards.compact{grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:18px}
.cards.compact .cbody{padding:16px 18px 18px}
.cards.compact h3{font-size:17px}
.cards.compact p{font-size:14.5px}
.cards.compact .more{display:none}
/* experience: older roles folded */
.earlier{max-width:860px;margin-top:28px}
.earlier summary{cursor:pointer;display:inline-flex;align-items:center;gap:8px;font-weight:500;font-size:15px;color:var(--fg);
padding:8px 16px;border:1px solid var(--line-strong);border-radius:999px;list-style:none;background:var(--card)}
.earlier summary::-webkit-details-marker{display:none}
.earlier summary::after{content:"+";font-weight:600;color:var(--fg-faint)}
.earlier[open] summary::after{content:"\2212"}
.earlier[open] summary{margin-bottom:28px}
/* about: principles beside the story */
.principles{list-style:none;margin:28px 0 0;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:14px}
.principles li{padding:16px 18px;border:1px solid var(--line);border-radius:var(--r);background:var(--card)}
.principles b{display:block;font-size:15.5px;font-weight:600;margin-bottom:4px;color:var(--fg)}
.principles span{display:block;font-size:14.5px;color:var(--fg-soft);line-height:1.55}
@media(max-width:640px){.principles{grid-template-columns:1fr}}
.side{display:grid;gap:20px;align-self:start}
/* notes */
.notes{display:grid;gap:0;border:1px solid var(--line);border-radius:var(--r);background:var(--card);box-shadow:var(--shadow);overflow:hidden;max-width:920px}
.note{display:grid;grid-template-columns:150px 1fr auto;gap:8px 28px;align-items:baseline;padding:24px 28px;color:var(--fg);border-top:1px solid var(--line);transition:background-color .15s}
.note:first-child{border-top:0}
.note:hover{background:var(--accent-soft);text-decoration:none}
.note time{font-size:13.5px;font-weight:500;color:var(--fg-faint);font-variant-numeric:tabular-nums}
.note h3{font-size:19px;margin:0 0 4px;font-weight:650;letter-spacing:-.02em;line-height:1.3}
.note p{margin:0;font-size:15px;color:var(--fg-soft);line-height:1.6}
.note .go{font-size:14px;font-weight:600;color:var(--fg);white-space:nowrap}
.note:hover .go{text-decoration:underline}
.feed{margin:16px 0 0;font-size:14px;color:var(--fg-faint)}
.feed a{color:var(--fg-soft);text-decoration:underline}
@media(max-width:700px){.note{grid-template-columns:1fr;padding:20px}.note .go{display:none}}
.nbody h2{font-size:21px;margin:36px 0 8px}
.nbody p{font-size:17.5px;line-height:1.7;color:var(--fg-soft);margin:0 0 16px}
.nbody p:first-child{color:var(--fg);font-size:19px}
.related{margin-top:40px;padding-top:22px;border-top:1px solid var(--line);font-size:15px;color:var(--fg-faint)}
.related a{color:var(--fg);font-weight:500;text-decoration:underline}
"""

CSS_VER = None  # set from the CSS content before writing

JS_THEME = """(function(){var r=document.documentElement,t=document.getElementById('tt'),s=null;
try{s=localStorage.getItem('theme')}catch(e){}
if(s)r.setAttribute('data-theme',s);
t.addEventListener('click',function(){var c=r.getAttribute('data-theme');
if(!c)c='light';
var n=c==='dark'?'light':'dark';r.setAttribute('data-theme',n);
try{localStorage.setItem('theme',n)}catch(e){}});})();"""

JS_FILTER = """(function(){var f=document.querySelector('.filters');if(!f)return;f.hidden=false;
var bs=f.querySelectorAll('button'),cs=document.querySelectorAll('.cards.compact .card');
bs.forEach(function(b){b.addEventListener('click',function(){var k=b.getAttribute('data-f');
bs.forEach(function(x){x.setAttribute('aria-pressed',x===b?'true':'false')});
cs.forEach(function(c){c.hidden=k!=='all'&&(' '+c.getAttribute('data-cats')+' ').indexOf(' '+k+' ')<0});});});})();"""

def head(title, desc, root, url, og="og-image.png", index=True, extra=""):
    # Search engines get one address per page: the form Cloudflare Pages serves (no ".html", home page with "/").
    CANON = (f'<link rel="canonical" href="{url + "/" if url == BASE else url}">\n' if index
             else '<meta name="robots" content="noindex">\n')
    RSS_LINK = (f'<link rel="alternate" type="application/rss+xml" title="Notes by {NAME}" href="{BASE}/feed.xml">\n'
                if PUBLISH_NOTES else "")
    NOTES_NAV = f'    <a href="{root}index.html#notes">Notes</a>\n' if PUBLISH_NOTES else ""
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{CANON}<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:site_name" content="{NAME}">
<meta property="og:image" content="{BASE}/{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{BASE}/{og}">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><rect width='100' height='100' rx='26' fill='%2309090b'/><text x='50' y='66' text-anchor='middle' font-size='44' font-weight='700' font-family='Inter,Arial,sans-serif' fill='%23fafafa'>MK</text></svg>">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap">
{RSS_LINK}<link rel="stylesheet" href="{root}style.css?v={CSS_VER}">
{extra}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="nav"><div class="wrap">
  <a class="brand" href="{root}index.html"><i aria-hidden="true">MK</i><span>{NAME}</span></a>
  <nav aria-label="Main">
    <a href="{root}index.html#work">Work</a>
{NOTES_NAV}    <a class="hide-sm" href="{root}index.html#experience">Experience</a>
    <a href="{root}index.html#about">About</a>
    <a class="cta" href="{root}index.html#contact">Contact</a>
  </nav>
  <button id="tt" type="button" aria-label="Switch between light and dark theme">◐</button>
</div></header>
"""

def person_ld():
    # Structured data (schema.org) for search engines: who the site belongs to. Facts only.
    data = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebSite", "@id": BASE + "/#website", "url": BASE + "/", "name": NAME, "inLanguage": "en"},
        {"@type": "ProfilePage", "@id": BASE + "/#profile", "url": BASE + "/", "isPartOf": {"@id": BASE + "/#website"},
         "mainEntity": {"@id": BASE + "/#person"}},
        {"@type": "Person", "@id": BASE + "/#person", "name": NAME, "url": BASE + "/",
         "image": BASE + "/img/headshot.jpg", "jobTitle": html.unescape(ROLE),
         "worksFor": {"@type": "Organization", "name": "Sweco"},
         "address": {"@type": "PostalAddress", "addressLocality": "Munich", "addressCountry": "DE"},
         "alumniOf": [{"@type": "CollegeOrUniversity", "name": "Technical University of Munich"},
                      {"@type": "CollegeOrUniversity", "name": "Alexandria University"}],
         "sameAs": [LINKEDIN, GITHUB]}]}
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + '</script>\n'

def contact(root):
    return f"""
<section id="contact"><div class="wrap"><div class="contact">
  <h2>Contact</h2>
  <div class="links">
    <a class="btn primary" href="mailto:{EMAIL}">Email</a>
    <a class="btn" href="{LINKEDIN}" rel="noopener">LinkedIn</a>
    <a class="btn" href="{GITHUB}" rel="noopener">GitHub</a>
  </div>
</div></div></section>
<footer><div class="wrap">
  <span>© 2026 {NAME} · Munich, Germany</span>
  <span>No trackers, no cookies.</span>
</div></footer>"""

def thumb_for(p):
    if p.get('tiles') and os.path.exists(os.path.join(SITE, p['tiles'])):
        return f'<img src="{p["tiles"]}" alt="" loading="lazy">'
    for kind, src, *_ in p['media']:
        if kind in ('img', 'imgn'):
            return f'<img src="{src}" alt="" loading="lazy">'
    return f'<div class="glyph"><b>{p["title"]}</b></div>'

# ---------------------------------------------------------------- index
def build_index():
    feat = [next(p for p in P if p['slug'] == s) for s in FEATURED]
    rest = [p for p in P if p['slug'] not in FEATURED]
    counts = {k: sum(k in p['cats'].split() for p in rest) for k, _ in CATS}
    chips = f'<button type="button" data-f="all" aria-pressed="true">All <small>{len(rest)}</small></button>' + "".join(
        f'<button type="button" data-f="{k}" aria-pressed="false">{label} <small>{counts[k]}</small></button>'
        for k, label in CATS if counts[k])

    def card(p, cls=""):
        hl = f'<div class="hl">{p["hl"]}</div>' if cls and p.get('hl') else ""
        return f"""
      <a class="card{cls}" href="projects/{p['slug']}.html" data-cats="{p['cats']}">
        <div class="thumb">{thumb_for(p)}</div>
        <div class="cbody">
          <span class="tag">{p['tag']}</span>
          <h3>{p['title']}</h3>
          <p>{p['card']}</p>{hl}
          <span class="more">View project →</span>
        </div>
      </a>"""
    featured = "".join(card(p, " feat") for p in feat)
    cards = "".join(card(p) for p in rest)

    def pillar(i, t, plain, ci, cats):
        tools = [x.strip() for c in ci for x in re.split(r"\s·\s", CAPS[c][2])]
        projs = [p for p in P if set(p['cats'].split()) & set(cats)]
        links = " · ".join(f'<a href="projects/{p["slug"]}.html">{p["title"]}</a>' for p in projs)
        return f"""<div class="pillar"><span class="num">0{i}</span><h3>{t}</h3><p>{plain}</p>
      <ul aria-label="Tools">{"".join(f"<li>{x}</li>" for x in tools)}</ul>
      <p class="see">Projects: {links}</p></div>"""
    pillars = "".join(pillar(i, *x) for i, x in enumerate(PILLARS, 1))
    also = "".join(f"<dt>{CAPS[c][0]}</dt><dd>{CAPS[c][2]}</dd>" for c in (4, 3))

    ways = "".join(f'<li><b>{t}</b><span>{b}</span></li>' for t, b in WAYS)
    def job(when, org, place, role, summary):
        return f"""
    <li><span class="when">{when}</span><div class="job">
      <h3>{org} <small>· {place}</small></h3><p class="jrole">{role}</p><p>{summary}</p>
    </div></li>"""
    note_rows = "".join(f"""
    <a class="note" href="notes/{n['slug']}.html"><time datetime="{n['date']}">{nice_date(n['date'])}</time>
      <div><h3>{n['title']}</h3><p>{n['lead']}</p></div><span class="go">Read →</span></a>""" for n in NOTES)
    notes_section = f"""<section id="notes"><div class="wrap">
  <div class="sec-head">
    <p class="eyebrow">Notes</p>
    <h2>Perspectives on BIM automation and AI</h2>
    <p>Short articles on the principles and checklists behind the projects above.</p>
  </div>
  <div class="notes">{note_rows}</div>
  <p class="feed">New notes are also available by <a href="feed.xml">RSS</a>.</p>
</div></section>

""" if PUBLISH_NOTES else ""
    recent = "".join(job(*j) for j in JOBS[:4])
    older = "".join(job(*j) for j in JOBS[4:])

    return head(f"{NAME} | BIM &amp; AI Solutions Architect",
                "Mohamed K. Mahdy is a BIM &amp; AI Solutions Architect at Sweco in Munich. Six years of software development for architecture and engineering: Revit and Navisworks add-ins, batch automation, cloud integrations and AI on BIM data.",
                "", BASE, "og-image.png?v=" + hashlib.sha1(open(os.path.join(SITE, "og-image.png"), "rb").read()).hexdigest()[:8],
                extra=person_ld() + '<meta name="google-site-verification" content="Gh_Y4zDJrPsQuyGixeHalLNtRG6ToXv2HcZ_dXotk8M">\n') + f"""
<main id="main">
<div class="hero band"><div class="wrap">
<div class="grid">
  <div>
    <p class="hello"><b aria-hidden="true"></b>Now: BIM &amp; AI Solutions Architect at Sweco, Munich</p>
    <h1>{NAME}</h1>
    <p class="role">{ROLE} · Munich</p>
    <p class="lede">{LEDE}</p>
    <p class="sub">Six years of software development for architecture and engineering teams in Egypt, the UAE
    and Germany.</p>
    <div class="links">
      <a class="btn primary" href="#work">View selected work</a>
      <a class="btn" href="#contact">Contact</a>
    </div>
  </div>
  <img class="photo" src="img/headshot.jpg" alt="Portrait of {NAME}" width="200" height="200">
</div>
  <div class="stats">
    <div class="stat"><b>~30</b><span>tools built</span></div>
    <div class="stat"><b>6</b><span>years in AEC</span></div>
    <div class="stat"><b>6</b><span>organisations</span></div>
    <div class="stat"><b>3</b><span>countries</span></div>
  </div>
</div></div>

<section id="work"><div class="wrap">
  <div class="sec-head">
    <p class="eyebrow">Selected work</p>
    <h2>Projects</h2>
    <p>Each project page describes the tool and lists its features, technical stack and screenshots.
    Technical terms are defined at the end of each page.</p>
  </div>
  <div class="featured">{featured}</div>
  <div class="sub-head"><h3>More projects</h3><span class="hint">The source code for most projects is private.</span></div>
  <div class="filters" role="group" aria-label="Filter projects" hidden>{chips}</div>
  <div class="cards compact">{cards}</div>
</div></section>

{notes_section}<section id="experience"><div class="wrap">
  <div class="sec-head">
    <p class="eyebrow">Experience</p>
    <h2>Professional experience</h2>
    <p>Six organisations and a freelance practice, in Cairo, Dubai and Munich.</p>
  </div>
  <ol class="timeline">{recent}</ol>
  <details class="earlier"><summary>Earlier roles, 2020 to 2024</summary><ol class="timeline">{older}</ol></details>
</div></section>

<section id="about"><div class="wrap">
  <div class="sec-head">
    <p class="eyebrow">About</p>
    <h2>Background</h2>
  </div>
  <div class="about">
  <div>
    <p>Architectural engineer by training (B.Sc., Alexandria University). Since 2020 I have developed
    software for architecture and engineering teams in Cairo, Dubai and Munich: Revit and Navisworks add-ins,
    automated model-checking and export pipelines, cloud integrations, Power BI reporting and AI tools on
    BIM data, alongside 18 freelance client projects.</p>
    <p>M.Sc. in Information Technologies for the Built Environment from the Technical University of Munich,
    completed in 2026. The programme covers semantic modelling and software engineering together with GIS,
    spatial data mining, photogrammetry and remote sensing.</p>
  </div>
  <div class="side">
  <div class="edu">
    <h3>Education</h3>
    <div><b>Technical University of Munich</b><span>M.Sc. Information Technologies for the Built Environment</span><em>2024 to 2026</em></div>
    <div><b>Information Technology Institute</b><span>Intensive Code Camp: BIM Automation Development</span><em>2022 · Giza</em></div>
    <div><b>Alexandria University</b><span>B.Sc. Architectural Engineering</span><em>2014 to 2020</em></div>
    <div><b>Autodesk</b><span>Certified Professional, Revit Architecture</span><em>2020</em></div>
  </div>
  <div class="edu">
    <h3>Languages</h3>
    <div><b>Arabic</b><span>Native</span></div>
    <div><b>English</b><span>Professional working (IELTS Academic 6.5)</span></div>
    <div><b>German</b><span>Elementary (A2)</span></div>
  </div>
  </div>
  </div>
</div></section>
</main>
{contact("")}
<script>{JS_THEME}
{JS_FILTER}</script>
</body></html>"""

# ---------------------------------------------------------------- card picture for a collection
# A project without screenshots (key `tiles`) gets a 1280 x 720 card picture of its tools as named
# tiles, taken from the feature list ("Name: what it does"), so a renamed tool updates the picture
# on the next build. Needs Pillow and the macOS system font; without them the card shows its title.
def build_tiles(p):
    try:
        from PIL import Image, ImageDraw, ImageFont
        def sf(n, weight):
            f = ImageFont.truetype("/System/Library/Fonts/SFNS.ttf", n)
            f.set_variation_by_axes([100, min(96, max(17, n)), 400, weight])  # width, optical size, grade, weight
            return f
        sf(10, 400)
    except Exception:
        return False
    names = [f.split(":")[0] for f in p['features']]
    S = 2  # drawn at twice the size, then reduced, for smooth edges
    W, H, PAD, GAP, COLS = 1280 * S, 720 * S, 56 * S, 18 * S, 2
    rows = -(-len(names) // COLS)
    tw, th = (W - 2 * PAD - (COLS - 1) * GAP) // COLS, (H - 2 * PAD - (rows - 1) * GAP) // rows
    im = Image.new("RGB", (W, H), (250, 250, 250))
    d = ImageDraw.Draw(im)
    name_f, init_f = sf(44 * S, 590), sf(26 * S, 640)
    icon = th - 2 * 20 * S
    for i, name in enumerate(names):
        x, y = PAD + (i % COLS) * (tw + GAP), PAD + (i // COLS) * (th + GAP)
        d.rounded_rectangle([x, y + 2 * S, x + tw, y + th + 2 * S], 16 * S, fill=(240, 240, 241))  # soft drop
        d.rounded_rectangle([x, y, x + tw, y + th], 16 * S, fill=(255, 255, 255), outline=(228, 228, 231), width=2 * S)
        ix, iy = x + 20 * S, y + (th - icon) // 2
        d.rounded_rectangle([ix, iy, ix + icon, iy + icon], 14 * S, fill=(24, 24, 27))
        initials = "".join(w[0] for w in name.split() if w[0].isupper())[:2]
        d.text((ix + icon / 2, iy + icon / 2), initials, font=init_f, fill=(250, 250, 250), anchor="mm")
        d.text((ix + icon + 24 * S, y + th / 2), name, font=name_f, fill=(24, 24, 27), anchor="lm")
    im = im.resize((W // S, H // S), Image.LANCZOS)
    im.save(os.path.join(SITE, p['tiles']), optimize=True)
    return True

# ---------------------------------------------------------------- link preview images
# One 1200 x 630 card per project page, so a shared link (LinkedIn, Teams, Slack) shows the project
# itself. Needs Pillow and the macOS system fonts; without them the shared og-image.png is used.
def build_og(p):
    try:
        from PIL import Image, ImageDraw, ImageFont
        F = "/System/Library/Fonts/"
        bold = lambda n: ImageFont.truetype(F + "Supplemental/Arial Bold.ttf", n)
        sans = lambda n: ImageFont.truetype(F + "SFNS.ttf", n)
        mono = lambda n: ImageFont.truetype(F + "Menlo.ttc", n)
        bold(10)
    except Exception:
        return False
    W, H, CHARCOAL = 1200, 630, (9, 9, 11)
    im = Image.new("RGB", (W, H), CHARCOAL)
    grid = Image.new("RGBA", (W, H), (0, 0, 0, 0)); g = ImageDraw.Draw(grid)
    for r in range(420, 0, -6):  # soft blue glow top right
        g.ellipse([W - 260 - r, -140 - r, W - 260 + r, -140 + r], fill=(255, 255, 255, max(0, int(2 * (1 - r / 420) ** 1.5 * 10))))
    im.paste(grid, (0, 0), grid)
    d = ImageDraw.Draw(im)
    shot = next((src for kind, src, *_ in p['media'] if kind in ('img', 'imgn')), None)
    tw = 470 if shot else 1000

    def wrap(text, font, width, lines):
        out, cur = [], ""
        for w in text.split():
            t = (cur + " " + w).strip()
            if d.textlength(t, font=font) <= width: cur = t
            else: out.append(cur); cur = w
        out.append(cur)
        if len(out) > lines:
            out = out[:lines]; out[-1] = out[-1].rstrip(".,:;") + "..."
        return out

    x, y = 64, 64
    d.text((x, y), "MOHAMED K. MAHDY", font=mono(19), fill=(161, 161, 170)); y += 52
    title = html.unescape(p['title'])
    for size in (64, 56, 48):
        tl = wrap(title, bold(size), tw, 3)
        if len(tl) <= 2 or size == 48: break
    for line in tl:
        d.text((x, y), line, font=bold(size), fill="white"); y += int(size * 1.12)
    y += 10
    d.text((x, y), html.unescape(p['tag']).upper(), font=mono(19), fill=(212, 212, 216)); y += 48
    for line in wrap(html.unescape(p['card']), sans(26), tw, 6 if shot else 4):
        d.text((x, y), line, font=sans(26), fill=(228, 228, 231)); y += 37
    d.text((x, H - 64), DOMAIN, font=mono(18), fill=(212, 212, 216))

    if shot:
        bx, by, bw, bh = 576, 56, 568, 518
        src = Image.open(os.path.join(SITE, shot)).convert("RGB")
        scale = max(bw / src.width, bh / src.height)
        src = src.resize((round(src.width * scale), round(src.height * scale)), Image.LANCZOS)
        src = src.crop((0, 0, bw, bh))
        shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(shadow).rounded_rectangle([bx + 6, by + 10, bx + bw + 6, by + bh + 10], 16, fill=(0, 0, 0, 70))
        im.paste(shadow, (0, 0), shadow)
        mask = Image.new("L", (bw, bh), 0); ImageDraw.Draw(mask).rounded_rectangle([0, 0, bw - 1, bh - 1], 14, fill=255)
        im.paste(src, (bx, by), mask)
        d.rounded_rectangle([bx, by, bx + bw - 1, by + bh - 1], 14, outline=(255, 255, 255), width=2)
    os.makedirs(os.path.join(SITE, 'og'), exist_ok=True)
    im.save(os.path.join(SITE, 'og', p['slug'] + '.png'), optimize=True)
    return True

# ---------------------------------------------------------------- project page
def build_project(i, p):
    gal = ""
    if p['media']:
        items = ""
        for kind, src, cap, *rest in p['media']:
            note = rest[0] if rest else ""
            if kind == 'video':
                el, cls = f'<video src="../{src}" controls muted playsinline preload="metadata"></video>', ''
            else:
                el = f'<a href="../{src}" target="_blank" rel="noopener"><img src="../{src}" alt="{cap}" loading="lazy"></a>'
                cls = ' class="narrow"' if kind == 'imgn' else ''
            items += f'<figure{cls}>{el}<figcaption><b>{cap}</b>{f"<span>{note}</span>" if note else ""}</figcaption></figure>'
        gal = f"""<section><div class="wrap">
  <div class="sec-head"><p class="eyebrow">Gallery</p><h2>Screenshots and demonstrations</h2></div>
  <div class="gallery">{items}</div>
</div></section>"""

    body = "".join(f"<p>{b}</p>" for b in p['body'])
    text = " ".join([p['title'], p['card'], p['result']] + p['body'] + p.get('features', []))
    text = re.sub(r"<[^>]+>", " ", text)
    # Everyday words (add-in, family, sheet...) match in any case; acronyms and names only as written.
    terms = [(t, d) for t, rx, d in GLOSSARY if re.search(rx, text, 0 if t.isupper() or " " in t or t in ("Revit", "Navisworks", "Speckle") else re.I)]
    gloss = ('<h2>Glossary</h2><dl class="gloss">' + "".join(f"<div><dt>{t}</dt><dd>{d}</dd></div>" for t, d in terms) + '</dl>') if terms else ""
    # On a collection page (key `tiles`) each entry is "Tool name: what it does", shown as a tool list with the name in bold.
    def feat(f):
        name, sep, rest = f.partition(": ") if p.get('tiles') else ("", "", f)
        return f"<strong>{html.escape(name, quote=False)}</strong>: {html.escape(rest, quote=False)}" if sep else html.escape(f, quote=False)
    feats = (f'<h2>{"Tools" if p.get("tiles") else "Features"}</h2><ul class="features">' + "".join(f"<li>{feat(f)}</li>" for f in p['features']) + '</ul>') if p.get('features') else ""
    res = f'<div class="result"><span>Result</span>{p["result"]}</div>' if p['result'] else ""
    pnote = f'<p class="pnote">{p["note"]}</p>' if p.get('note') else ""
    chips = "".join(f"<li>{s}</li>" for s in p['stack'])
    prev, nxt = P[i - 1], P[(i + 1) % len(P)]

    # og:url is the address without ".html", the form Cloudflare Pages serves.
    og_file = os.path.join(SITE, 'og', p['slug'] + '.png')
    # The version is the image's content hash, so link previews refresh whenever the image changes.
    og = (f"og/{p['slug']}.png?v={hashlib.sha1(open(og_file, 'rb').read()).hexdigest()[:8]}"
          if os.path.exists(og_file) else "og-image.png")
    return head(f"{p['title']} | {NAME}", html.unescape(p['card']), "../",
                f"{BASE}/projects/{p['slug']}", og) + f"""
<main id="main">
<div class="band"><div class="wrap read">
  <a class="crumb" href="../index.html#work">← All projects</a>
  <div class="phead">
    <span class="tag">{p['tag']}</span>
    <h1>{p['title']}</h1>
    <p class="subtitle">{p['head']}</p>
    <ul class="chips" aria-label="Built with">{chips}</ul>
  </div>
</div></div>
<section><div class="wrap read pbody">
  <h2>Overview</h2>
  {body}
  {res}
  {feats}
  {gloss}
  {pnote}
</div></section>
{gal}
<section><div class="wrap"><div class="pn">
  <a href="{prev['slug']}.html"><small>← Previous project</small><b>{prev['title']}</b></a>
  <a class="next" href="{nxt['slug']}.html"><small>Next project →</small><b>{nxt['title']}</b></a>
</div></div></section>
</main>
{contact("../")}
<script>{JS_THEME}</script>
</body></html>"""

# ---------------------------------------------------------------- note page
def build_note(n):
    parts = []
    for b in n['body']:
        parts.append(f"<h2>{b[3:]}</h2>" if b.startswith("## ") else f"<p>{b}</p>")
    rel = [p for p in P if p['slug'] in n.get('related', [])]
    related = ('<p class="related">Related projects: ' + " · ".join(
        f'<a href="../projects/{p["slug"]}.html">{p["title"]}</a>' for p in rel) + '</p>') if rel else ""
    # Each note gets its own link-preview card (og/note-<slug>.png), built like the project cards.
    og_file = os.path.join(SITE, 'og', 'note-' + n['slug'] + '.png')
    og = (f"og/note-{n['slug']}.png?v={hashlib.sha1(open(og_file, 'rb').read()).hexdigest()[:8]}"
          if os.path.exists(og_file) else "og-image.png")
    return head(f"{n['title']} | {NAME}", html.escape(n['lead'], quote=True), "../", f"{BASE}/notes/{n['slug']}", og) + f"""
<main id="main">
<div class="band"><div class="wrap read">
  <a class="crumb" href="../index.html#notes">← All notes</a>
  <div class="phead">
    <span class="tag">Note · <time datetime="{n['date']}">{nice_date(n['date'])}</time></span>
    <h1 style="font-size:clamp(30px,4.6vw,44px);line-height:1.12">{n['title']}</h1>
    <p class="subtitle">{n['lead']}</p>
  </div>
</div></div>
<section><div class="wrap read pbody nbody">
  {"".join(parts)}
  {related}
</div></section>
</main>
{contact("../")}
<script>{JS_THEME}</script>
</body></html>"""

def build_404():
    # Cloudflare Pages serves this file, with status 404, for any address that does not exist.
    return head(f"Page not found | {NAME}", "The requested page does not exist.", "/", BASE, index=False) + f"""
<main id="main">
<div class="hero band"><div class="wrap">
  <p class="hello">Error 404</p>
  <h1>Page not found</h1>
  <p class="sub">The address may have changed or may have been entered incorrectly.</p>
  <div class="links">
    <a class="btn primary" href="/">Return to the home page</a>
    <a class="btn" href="/#work">View projects</a>
  </div>
</div></div>
</main>
<footer><div class="wrap">
  <span>© 2026 {NAME} · Munich, Germany</span>
  <span>No trackers, no cookies.</span>
</div></footer>
<script>{JS_THEME}</script>
</body></html>"""

def build_feed():
    from email.utils import format_datetime
    from datetime import datetime, timezone
    items = "".join(f"""
  <item><title>{html.escape(n['title'])}</title><link>{BASE}/notes/{n['slug']}</link>
  <guid>{BASE}/notes/{n['slug']}</guid><pubDate>{format_datetime(datetime.fromisoformat(n['date']).replace(hour=8, tzinfo=timezone.utc))}</pubDate>
  <description>{html.escape(n['lead'])}</description></item>""" for n in NOTES)
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0"><channel>
  <title>Notes by {NAME}</title><link>{BASE}/#notes</link>
  <description>Short write-ups on BIM automation and AI on BIM data.</description><language>en</language>{items}
</channel></rss>
"""

# Old page names point to the current ones, so earlier links keep working.
REDIRECTS = {"genq": "boq-builder", "qubecta": "boq-builder", "rifadex": "interior-finishes", "bimnox": "bim-batch", "batch-tools": "bim-batch", "model-health": "bim-batch", "revit-batch": "bim-batch", "rimacos": "clash-matrix"}

# ---------------------------------------------------------------- write
os.makedirs(OUT_PROJ, exist_ok=True)
open(os.path.join(SITE, "CNAME"), "w").write(DOMAIN + "\n")
CSS_VER = hashlib.sha1(CSS.encode()).hexdigest()[:8]
open(os.path.join(SITE, 'style.css'), 'w').write(CSS)
for p in P:
    if p.get('tiles'):
        build_tiles(p)
open(os.path.join(SITE, 'index.html'), 'w').write(build_index())
og_made = [build_og(p) for p in P]
if PUBLISH_NOTES:
    for n in NOTES:
        build_og(dict(slug='note-' + n['slug'], title=n['title'], tag='Note · ' + nice_date(n['date']), card=n['lead'], media=[]))
for i, p in enumerate(P):
    open(os.path.join(OUT_PROJ, p['slug'] + '.html'), 'w').write(build_project(i, p))
OUT_NOTES = os.path.join(SITE, 'notes')
if PUBLISH_NOTES:
    os.makedirs(OUT_NOTES, exist_ok=True)
    for n in NOTES:
        open(os.path.join(OUT_NOTES, n['slug'] + '.html'), 'w').write(build_note(n))
    open(os.path.join(SITE, 'feed.xml'), 'w').write(build_feed())
else:
    # remove anything an earlier build left behind
    import shutil
    shutil.rmtree(OUT_NOTES, ignore_errors=True)
    for stale in ['feed.xml'] + [os.path.join('og', 'note-' + n['slug'] + '.png') for n in NOTES]:
        if os.path.exists(os.path.join(SITE, stale)):
            os.remove(os.path.join(SITE, stale))
open(os.path.join(SITE, '404.html'), 'w').write(build_404())
for old, new in REDIRECTS.items():
    open(os.path.join(OUT_PROJ, old + '.html'), 'w').write(
        f'<!doctype html><meta charset="utf-8"><title>Moved</title>'
        f'<meta http-equiv="refresh" content="0; url={new}.html"><link rel="canonical" href="{BASE}/projects/{new}">'
        f'<p>This page moved to <a href="{new}.html">{new}.html</a>.</p>')
# Cloudflare Pages answers these with a real 301 before the HTML stubs above are ever served.
open(os.path.join(SITE, '_redirects'), 'w').write("".join(
    f"/projects/{old} /projects/{new} 301\n/projects/{old}.html /projects/{new} 301\n" for old, new in REDIRECTS.items())
    # old note addresses go to the home page instead of a not-found page
    + ("" if PUBLISH_NOTES else "/notes/* / 302\n/feed.xml / 302\n"))
# For search engines: the list of pages, permission to crawl them, and two rules that keep copies out of the index
# (the project's pages.dev address, and the page the preview image is rendered from).
open(os.path.join(SITE, 'sitemap.xml'), 'w').write(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{u}</loc></url>\n" for u in [BASE + "/"] + [f"{BASE}/projects/{p['slug']}" for p in P])
    + '</urlset>\n')
open(os.path.join(SITE, 'robots.txt'), 'w').write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
open(os.path.join(SITE, '_headers'), 'w').write(
    "https://:project.pages.dev/*\n  X-Robots-Tag: noindex\n\n/_og-source*\n  X-Robots-Tag: noindex\n")
print(f"built: index.html, style.css, {len(P)} project pages, {len(NOTES) if PUBLISH_NOTES else 0} notes, {sum(og_made)} preview images")
for p in P:
    n = len(p['media'])
    print(f"  projects/{p['slug']}.html  ({n} media)" if n else f"  projects/{p['slug']}.html")

#!/usr/bin/env python3
"""Static site generator for mohamedkmahdy.com (hosted on Cloudflare Pages, deployed on every push to main).
Run: python3 build.py   (from the site/ directory)"""
import os, re, html, hashlib, json, struct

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

# One primary platform per project. Hybrid workflows keep their secondary platform
# in the project details. The order here also drives previous and next links.
PLATFORMS = [
    ("revit", "Revit plugins", [
        "interior-finishes", "boq-builder", "draftpraxis", "mep-connect", "clash-assist", "component-catalog",
        "panel-generator", "panel-drawings", "panel-scheduler", "panel-tagger", "auto-joiner",
        "worksets-manager", "value-harmonizer", "parameter-transfer", "group-membership",
        "legend-builder", "linked-callouts", "cloud-revisions", "family-validation",
        "transfer-types", "handover-cleanup", "revit-transmitter",
        "clear-height", "coordinate-check", "opening-requests", "parameter-standard",
        "schema-link", "view-sheet-standard", "workset-assistant",
    ]),
    ("desktop", "Desktop apps", ["acc-integrations", "bim-batch", "sheet-bulk-export"]),
    ("web", "Web apps", ["aps-raumbuch", "clash-matrix", "wip-to-shared", "bimplusai"]),
    ("navisworks", "Navisworks plugins", ["clash-management"]),
    ("speckle", "Speckle", ["speckle-llm", "speckle-viewer"]),
    ("power-bi", "Offline dashboards", ["bim-analytics"]),
]

# ---------------------------------------------------------------- projects
SHEET_EXPORT = [('img',
  'img/sheet-bulk-export-start.png',
  'Creating a sheet export job',
  'Sheet Bulk Export is a separate companion app for PDF and DWG output. The screens show a sample job.'),
 ('img', 'img/sheet-bulk-export-job.png', 'Source models and job settings', ''),
 ('img', 'img/sheet-bulk-export-checks.png', 'Checks before export', ''),
 ('img', 'img/sheet-bulk-export-pdf.png', 'PDF files by sheet or model', ''),
 ('img', 'img/sheet-bulk-export-dwg.png', 'DWG export settings', ''),
 ('img', 'img/sheet-bulk-export-layers.png', 'Client layer table', ''),
 ('img', 'img/sheet-bulk-export-results.png', 'Sheet export results', '')]

P = [
dict(slug="bim-batch", title="BIM Batch", tag="Revit 2023 to 2027 · batch", cats="revit cloud",
  card="Runs model checks and exports across dozens of Revit models on a schedule, without anyone at the computer.",
  head="Scheduled checks and exports across many Revit models.",
  stack=["C#", ".NET Framework 4.8 / .NET 8 / .NET 10", "Revit API", "WPF", "Autodesk Platform Services", "Windows Task Scheduler"],
  body=["<strong>BIM Batch</strong> is a desktop application with a companion add-in that runs inside Revit without a window. It performs seven tasks in a single pass: an Autodesk Model Checker run, IFC and NWC exports, PDF and DWG exports of the sheets, a model health report and a change report. It starts the appropriate installed version of Revit in the background, opens each model once, runs every selected task and closes the model without saving.",
        "Models are taken from four sources: selected models in Autodesk Construction Cloud (ACC), an entire ACC folder, a local or network folder, or a fixed list of files. Folders are read again at every run, so newly added models are included, and the results can be uploaded back to ACC.",
        "A model that has not changed since the last successful run is skipped. All output is written to a single folder, together with a history workbook for Excel and Power BI and an optional Teams message after each run.",
        "Three single-task editions share the BIM Batch codebase. <strong>Bulk Model Checker</strong> runs model checks, while <strong>IFC Bulk Export</strong> and <strong>NWC Bulk Export</strong> handle exports. <a href='sheet-bulk-export.html'>Sheet Bulk Export</a> is a separate application for exporting sheets to PDF and DWG.",
        "One codebase covers Revit 2023 to 2027 and directs each model to an installed version of Revit that can open it. The interface is available in German and English, and installation is per user, without administrator rights."],
  result="",
  hl="<strong>One codebase</strong> covers Revit 2023 to 2027 and directs each model to an installed version of Revit that can open it. The interface is available in German and English, and installation is per user, without administrator rights.",
  extra_galleries=[('bulk-model-checker', 'Bulk Model Checker', [
      ('img', 'img/bulk-model-checker-first-run.png', 'Creating a model check job',
       'The single-task edition guides you through choosing models, setting up checks and scheduling a run. These screens use sample data.'),
      ('img', 'img/bulk-model-checker-models.png', 'Revit models selected from Autodesk Construction Cloud',
       'The job lists the Revit version that saved each model and the version that will run the check.'),
      ('img', 'img/bulk-model-checker-settings.png', 'Model check settings and report options',
       'Choose a check set, apply discipline rules and save an HTML report alongside the Excel report.'),
  ]), ('ifc-bulk-export', 'IFC Bulk Export', [
      ('img', 'img/ifc-bulk-export-first-run.png', 'Creating an IFC export job',
       'Choose the Revit models and an output folder, then run the export immediately or schedule it for later.'),
      ('img', 'img/ifc-bulk-export-models.png', 'Four cloud models queued for IFC export',
       'The sample job opens each model in a compatible version of Revit and uses the IFC 2x3 Coordination View 2.0 preset.'),
      ('img', 'img/ifc-bulk-export-settings.png', 'IFC export scope and upload settings',
       'Export entire models or selected 3D views, skip unchanged files and upload the results to an ACC folder.'),
  ]), ('nwc-bulk-export', 'NWC Bulk Export', [
      ('img', 'img/nwc-bulk-export-first-run.png', 'Creating an NWC export job',
       'Select models from Autodesk Construction Cloud or a local drive to create Navisworks files.'),
      ('img', 'img/nwc-bulk-export-models.png', 'A weekly NWC export for four Revit models',
       'The sample job uses shared coordinates so the exported models line up in Navisworks.'),
      ('img', 'img/nwc-bulk-export-settings.png', 'NWC view selection and element properties',
       'This job exports a 3D view whose name contains “Navisworks”. If no view matches, it exports the whole model. Both include element IDs and properties.'),
  ]), ('sheet-bulk-export', 'Sheet Bulk Export', SHEET_EXPORT)],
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
  media=[]),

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
  media=[]),

dict(slug="clash-matrix", title="Clash Matrix", tag="openBIM · clash matrices", cats="clash",
  card="Replaces a large, manually completed clash matrix with a small set of rules, then generates the clash tests for Navisworks and for open-source tools.",
  head="A clash matrix and its clash tests, generated from rules.",
  stack=["Python", "IfcOpenShell / IfcClash", "IDS 1.0", "BCF", "Navisworks XML", "openpyxl", "pytest"],
  body=["<strong>Clash Matrix</strong> generates a complete clash matrix, and the files required to run it, from a short list of rules: search sets and clash tests for Navisworks, clash sets for the open-source IfcClash tool with BCF results, an IDS file that verifies that the models contain what the groups select on, and an Excel matrix and HTML report for the BIM execution plan.",
        "A rule defines how two sets of elements are tested against each other. Each side can be all elements, a discipline, a tag or a single group, and the most specific rule takes precedence. The matrix, the groups and the rules are edited in a browser-based editor.",
        "Groups select elements by IFC class and type, property filters and classification codes, and models are identified by their ISO 19650 file names, so the same matrix also runs on open tools."],
  result="A conventional 133-group matrix of <strong>8,778 cells</strong> is reproduced from <strong>4 rules</strong>, and the merged output requires <strong>79 clash tests</strong> instead of 8,778.",
  media=[]),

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
  media=[]),

dict(slug="boq-builder", thumb="img/boq-builder-tabs.jpg", title="BOQ Builder", tag="Revit · cost planning", cats="revit",
  card="Turns the quantities in a Revit model into a priced bill of quantities and a cost plan, exported to Excel, PDF or the German GAEB tender format.",
  head="A priced bill of quantities and a cost plan from a Revit model.",
  stack=["C#", "Revit API 2022 to 2027", ".NET Framework 4.8 / .NET 8 / .NET 10", "ClosedXML", "PDFsharp", "GAEB DA XML 3.3", "xUnit"],
  body=["<strong>BOQ Builder</strong> is an add-in for Revit 2022 to 2027. Each element type is assigned a unit, a section in the bill (CSI MasterFormat 2018, RICS NRM2 or a custom list), a group in the cost plan (UniFormat, RICS NRM1, DIN 276 or a custom list), a rate and a description. The add-in suggests these values from earlier projects, from codes already in the model, and from the name and materials of each type. Every suggestion states its basis, and nothing is changed until it has been reviewed.",
        "The add-in measures the model and produces the bill by trade and the cost plan by building element, with the cost per m² of floor area and additions for site overheads, contingency and VAT. It exports to Excel, PDF and CSV, and to <strong>GAEB DA XML</strong>, the format used by German tendering and costing software, validated against the official schemas. The cost codes are written back to the model, so that Revit schedules and IFC exports include them.",
        "The whole model is measured in one pass, with filters for construction phase, design option and floor, and linked models that are placed more than once are counted accordingly. Categories are matched by Revit's internal IDs, so the add-in works in any Revit language. Doors and windows can take their cost group from the wall or roof that hosts them, and walls and floors from whether they are external or load-bearing."],
  result="Tested inside Revit on Autodesk's Snowdon Towers sample model: <strong>392 types, 294 suggestions, 136 bill lines</strong>, a cost plan by element, and a GAEB export that passes the official 3.3 schemas.",
  media=[]),

dict(slug="interior-finishes", title="Interior Finishes", tag="Revit · interior finishes", cats="revit",
  card="Models the wall, floor, skirting and ceiling finishes of every room in Revit and keeps them correct when the design changes.",
  head="Wall, floor, skirting and ceiling finishes modelled per room in Revit.",
  stack=["C#", "Revit API 2023 to 2027", ".NET Framework 4.8 / .NET 8 / .NET 10", "WPF", "extensible storage", "no third-party libraries"],
  body=["<strong>Interior Finishes</strong> is a Revit add-in that models the wall, floor, skirting and ceiling finishes of rooms. A finish is selected for each room, individually or for many rooms at once, in the current model or in a linked architect's model. The add-in creates a finish wall along each side of the room, a floor with cut-outs for columns and shafts, skirting that stops at doors, and a ceiling at room height. Door and window openings in the walls behind are cut through the finish walls. Lengths are displayed and entered in the project's own units.",
        "Every change is shown before anything is modelled. On a repeat run, existing finishes are updated and no duplicates are created, so tags and schedules remain valid: a new code changes the type, a room that has changed shape is remodelled, openings follow relocated doors, and a wall moved by up to 500 mm keeps its finish. A type that was changed manually is retained. The linked model is never modified.",
        "Finish types and materials are edited in a table or in Excel, where a new row creates a new type, with an optional naming convention. A single settings file holds the company standard."],
  result="Tested end to end inside Revit, with 57 checks in Revit 2026: modelling, remodelling, manual edits, door openings, a moved and rotated linked model, and an Excel round trip. <strong>One codebase for Revit 2023 to 2027</strong>, with no third-party libraries.",
  media=[('img',
          'img/interior-finishes-room-finishes.png',
          'Room Finishes',
          'Assign finish codes by room, then save and draw. The window shows sample data.'),
         ('img',
          'img/interior-finishes-finish-types.png',
          'Finish Types',
          'Edit types here or in Excel; a row marked NEW creates a new type.'),
         ('img',
          'img/interior-finishes-materials.png',
          'Finish Materials',
          'The same table and Excel round trip for materials.'),
         ('img',
          'img/interior-finishes-settings.png',
          'Settings',
          'The company standard: finish parameters, types, materials, naming and Excel.')]),

# `thumb` is the card picture on the home page and in link previews: the tool's own window or panel,
# on a light background. The panel previews include the header and link to full views.
dict(slug="clash-assist", title="Clash Assist", tag="Revit · MEP clashes", cats="revit clash",
  card="Finds where pipes and ducts clash with structure and other MEP elements, also in linked models, and proposes a tested bypass for each clash.",
  head="A Revit add-in that proposes bypasses for pipe and duct clashes.",
  stack=["C#", "Revit API 2023 to 2027", ".NET Framework 4.8 / .NET 8 / .NET 10", "WPF", "Navisworks XML", "no third-party libraries"],
  body=["<strong>Clash Assist</strong> is a Revit add-in for building services (MEP) engineers. It finds where pipes and ducts clash with structure, with each other and with other MEP elements, in the open model and in linked models, and proposes a tested bypass for each clash: an offset up, down or sideways with 45 or 90 degree fittings from the routing preferences, keeping a set clearance.",
        "The search covers the active view, the selected pipes and ducts, or the pipes and ducts named in a Navisworks XML clash report. Each row of the result is one clash, or several clashes along one pipe or duct that a single bypass clears, with the proposal or the reason why there is none. Selecting a row selects the elements in Revit, zooms to the overlap and draws the bypass in the panel.",
        "A proposal is applied one clash at a time, or the ticked proposals one after the other, and each bypass is one step that Undo reverses. A failed fitting or a new clash rolls the bypass back. Whole systems are never rerouted, structure and linked models are never changed, and a clash without a clean bypass is listed with its reason and left as it is."],
  result="",
  thumb="img/clash-assist.png",
  media=[('imgn', 'img/clash-assist-results.png', 'Clashes and possible routes', ''),
   ('imgn', 'img/clash-assist-bypass.png', 'Side view of a proposed bypass', ''),
   ('imgn', 'img/clash-assist-applied.png', 'Result after applying a proposal', '')]),

dict(slug="mep-connect", title="MEP Connect", tag="Revit · MEP", cats="revit",
  card="Connects two open pipe or duct ends with straight pieces and the fittings from the routing preferences, after a plan and elevation preview.",
  head="A Revit add-in that connects open pipe and duct ends.",
  stack=["C#", "Revit API 2023 to 2027", ".NET Framework 4.8 / .NET 8 / .NET 10", "WPF", "no third-party libraries"],
  body=["<strong>MEP Connect</strong> is a Revit add-in that connects two open ends of pipes or ducts with straight pieces and the fittings defined in the routing preferences of the pipe or duct type: in line, with an offset, at a corner, up or down to another level, and with a change of size.",
        "The two ends are picked in the model or taken from the selection. The panel draws the route as a plan view and an elevation, with its dimensions and a list of checks. Optionally, Revit builds the pieces as a trial and removes them at once, and the preview then lists the fittings that Revit actually placed.",
        "One button builds the pieces and fittings in one step that Undo reverses. The two ends stay where they are and no other element is changed. A case that cannot be solved cleanly is refused with the reason, and nothing is changed."],
  result="",
  thumb="img/mep-connect.png",
  media=[('imgn', 'img/mep-connect-offset.png', 'Offset connection', ''),
   ('imgn', 'img/mep-connect-riser.png', 'Riser connection', ''),
   ('imgn', 'img/mep-connect-applied.png', 'Details of the completed connection', '')]),

dict(slug="value-harmonizer", title="Value Harmonizer", tag="Revit · parameter values", cats="revit data",
  card="Compares parameter values with a list of allowed values and synonyms, proposes the allowed spelling for each variant and replaces the approved values in one step.",
  head="A Revit add-in that unifies the spelling of parameter values.",
  stack=["C#", "Revit API 2023 to 2027", ".NET Framework 4.8 / .NET 8 / .NET 10", "WPF", "no third-party libraries"],
  body=["<strong>Value Harmonizer</strong> is a Revit add-in that compares the values of a text parameter with a reference list of allowed values and synonyms. For every value that has the same meaning but a different spelling, it proposes the allowed spelling with a confidence and a reason, and it replaces the approved values in one step that Undo reverses. Approved mappings that were not obvious are added to the list as synonyms, so that the next run finds them.",
        "The list is read from Excel, CSV or the add-in's own JSON format, in any of three layouts, and the Excel file itself is never changed. Where no list exists, the add-in groups the spellings found in the model, and the correct spelling chosen for each group becomes the list.",
        "Numbers must stay equal, so F30 never becomes F60. Read-only and formula-driven parameters are never written, type names, view names and sheet numbers are never offered, and linked models and family files are never changed."],
  result="",
  thumb="img/value-harmonizer.png",
  media=[('imgn', 'img/value-harmonizer-lists.png', 'Value lists', ''),
   ('imgn', 'img/value-harmonizer-clusters.png', 'Similar values grouped for review', ''),
   ('imgn', 'img/value-harmonizer-review.png', 'Reviewing standard values', '')]),

dict(slug="parameter-transfer", title="Parameter Transfer", tag="Revit · parameters", cats="revit data",
  card="Copies parameter values to related elements by rules, such as the number and name of the room an element lies in, also from linked models.",
  head="A Revit add-in that copies parameter values between related elements by rules.",
  stack=["C#", "Revit API 2023 to 2027", ".NET Framework 4.8 / .NET 8 / .NET 10", "WPF"],
  body=["<strong>Parameter Transfer</strong> is a Revit add-in that copies parameter values from one element to related elements by rules. The most common case is the number and name of the room an element lies in, copied into the floor, the ceiling, the wall, the door or the equipment itself. Values can also come from MEP spaces, from the areas of an area scheme, from the element's level or host, or from the element itself or its type.",
        "Rule sets are chosen from presets or defined by the user. A preview lists the values to be written and the elements that cannot be resolved, for example an element under several rooms. The transfer is one step that Undo reverses, and the report can be saved as an Excel file.",
        "Rooms, spaces and areas are also read from linked models, but elements in links are never written. Groups are never dissolved, and only project and shared parameters are written."],
  result="",
  thumb="img/parameter-transfer.png",
  media=[('imgn', 'img/parameter-transfer-rules.png', 'Parameter transfer rules', ''),
   ('imgn', 'img/parameter-transfer-preview.png', 'Preview of matching elements and values', ''),
   ('imgn', 'img/parameter-transfer-result.png', 'Transfer summary', '')]),

dict(slug="component-catalog", title="Component Catalog", tag="Revit · component catalogs", cats="revit data",
  card="Groups walls, floors, ceilings, roofs, doors and windows by their attributes, gives every combination a stable catalog code and exports the catalog to Excel and PDF.",
  head="A Revit add-in that builds a component catalog from the model.",
  stack=["C#", "Revit API 2023 to 2027", ".NET Framework 4.8 / .NET 8 / .NET 10", "WPF", "extensible storage", "no third-party libraries"],
  body=["<strong>Component Catalog</strong> is a Revit add-in for component catalogs. It reads defined attributes of the elements, builds the matrix of the distinct combinations with their counts, and gives every combination a catalog code such as AW-01, IW-01, T-01, F-01 or D-01. The codes are written into the elements in one step that Undo reverses, and the catalog is exported to Excel and PDF.",
        "The attributes are layer build-up, thickness, fire rating, load-bearing function and U-value for walls, floors, ceilings and roofs; size, fire rating, and the thickness and function of the host wall for doors; and size and host wall thickness for windows.",
        "Codes remain stable when the model changes. The register is stored in the model, known combinations keep their code, and new combinations receive the next free number. Codes can also be renamed, merged and split by hand."],
  result="",
  thumb="img/component-catalog.png",
  media=[('imgn', 'img/component-catalog-walls.png', 'Wall type matrix', ''),
   ('imgn', 'img/component-catalog-doors.png', 'Door type matrix', ''),
   ('imgn', 'img/component-catalog-floors.png', 'Floor type matrix', '')]),

dict(slug="legend-builder", title="Legend Builder", tag="Revit · legends", cats="revit",
  card="Creates and updates Revit legends of types, MEP systems, line styles, filled regions and materials, from vector elements only.",
  head="A Revit add-in that creates and updates legends.",
  stack=["C#", "Revit API 2023 to 2027", ".NET Framework 4.8 / .NET 8 / .NET 10", "WPF"],
  body=["<strong>Legend Builder</strong> is a Revit add-in that creates and updates legends from vector elements only: legend components, 2D family instances, detail lines, filled regions and text. It never places images.",
        "It makes legends of family and system types from one or several categories, of MEP systems as lines in their colours, and of line styles, filled regions, 2D symbols and materials. A legend covers the whole model, one view, or one sheet, on which it is then placed.",
        "Every run is one undo step after a preview, and a legend made by the add-in is updated in place. Layout profiles decide which fields a row holds and how the legend is laid out, and they are edited in a profile editor."],
  result="",
  thumb="img/legend-builder.png",
  media=[('imgn', 'img/legend-builder-categories.png', 'Category selection', ''),
   ('imgn', 'img/legend-builder-preview.png', 'Legend preview', ''),
   ('imgn', 'img/legend-builder-result.png', 'New legend summary', '')]),

dict(slug="linked-callouts", title="Linked Callouts", tag="Revit · linked models", cats="revit",
  card="Draws the detail callouts of a linked Revit model in the host plans, with the detail and sheet numbers of the linked model.",
  head="A Revit add-in that shows the callouts of a linked model in the host plans.",
  stack=["C#", "Revit API 2023 to 2027", ".NET Framework 4.8 / .NET 8 / .NET 10", "WPF"],
  body=["<strong>Linked Callouts</strong> is a Revit add-in that shows the detail callouts of a linked Revit model in the host model's own plans, with the detail number and sheet number of the linked model. Revit can show a linked view's text, tags and dimensions, but not its references, because they point to views and sheets that do not exist in the host model.",
        "The add-in reads the callouts of the linked plans and draws them in the host plans: the outline, a leader and a bubble with the detail number above and the sheet number below. Each host plan takes the references of one linked plan, proposed by level and name. Section marks, elevation marks, and callouts in sections and elevations are optional.",
        "One click updates everything after the link has changed, and one Undo reverses a run. Applying carries out exactly the preview: if the model has changed since, nothing is done and a new preview is shown. The linked model is only read."],
  result="",
  thumb="img/linked-callouts.png",
  media=[('imgn', 'img/linked-callouts-sections.png', 'Sections in the linked model', ''),
   ('imgn', 'img/linked-callouts-preview.png', 'Callout preview', ''),
   ('imgn', 'img/linked-callouts-result.png', 'Callout creation summary', '')]),

dict(slug="group-membership", title="Group Membership", tag="Revit · groups", cats="revit data",
  card="Writes the name of each element's group into a shared parameter, so that elements inside and outside groups can be filtered, scheduled and edited in bulk.",
  head="A Revit add-in that marks which elements belong to groups.",
  stack=["C#", "Revit API 2023 to 2027", ".NET Framework 4.8 / .NET 8 / .NET 10", "WPF"],
  body=["<strong>Group Membership</strong> is a Revit add-in that marks which elements are in groups. It writes the group name into a shared parameter: nested groups appear with the outer and the inner name, and elements outside groups carry no value. Elements outside groups can then be filtered, scheduled and edited in bulk.",
        "A preview shows how many values will be set, changed and removed before anything is written. On request, the add-in adds a view filter for the elements in groups. It also selects the elements outside groups, the members of selected groups with their nested groups, or the topmost groups, and lists the group types with their instance counts."],
  result="",
  thumb="img/group-membership.png",
  media=[('imgn', 'img/group-membership-types.png', 'Group type selection', ''),
   ('imgn', 'img/group-membership-preview.png', 'Preview of group membership changes', ''),
   ('imgn', 'img/group-membership-result.png', 'Update summary', '')]),

dict(slug="handover-cleanup", title="Handover Cleanup", tag="Revit · model handover", cats="revit",
  card="Makes a clean copy of a Revit model for handover from a reusable profile, and reports what was removed, what was kept and why.",
  head="A Revit add-in that prepares clean copies of models for handover.",
  stack=["C#", "Revit API 2023 to 2027", ".NET Framework 4.8 / .NET 8 / .NET 10", "WPF", "no third-party libraries"],
  body=["<strong>Handover Cleanup</strong> is a Revit add-in that makes a clean copy of a model for handover to the client. Driven by a reusable profile, it removes working views by view group and the sheets and schedules that are not delivered, detaches references (Revit links, CAD files, images and point clouds) and purges unused content.",
        "A preview with counts comes first, and the original model is never changed. A report in HTML and Excel records what was removed, what was kept and why.",
        "Several closed models can be cleaned in one run, after a dry run that writes a preview of each."],
  result="",
  thumb="img/handover-cleanup.png",
  media=[('imgn', 'img/handover-cleanup-preview.png', 'Protected views and proposed removals', ''),
   ('imgn', 'img/handover-cleanup-batch.png', 'Dry run across several models', ''),
   ('imgn', 'img/handover-cleanup-result.png', 'Batch cleanup summary', '')]),

dict(slug="wip-to-shared", title="WIP to Shared", tag="Autodesk Docs · web app", cats="cloud",
  card="A web app that copies published Revit cloud models from the WIP folders to the Shared folders of an Autodesk Docs project, per discipline.",
  head="A web app that copies published models from WIP to Shared in Autodesk Docs.",
  stack=["C#", "ASP.NET Core 8", "Autodesk Platform Services", "Data Management API", "OpenID Connect", "Docker"],
  body=["<strong>WIP to Shared</strong> is a web app that copies published Revit cloud models from the Work in Progress (WIP) folders to the Shared folders of an Autodesk Docs project, per discipline, so that nobody has to copy them by hand. Optionally, it first publishes the models without links.",
        "A preview lists the models with their versions and states before anything is copied. Copying runs on demand or on a schedule, weekly or every few hours, on the server, even when nobody is signed in.",
        "The app never deletes, renames or moves anything. It writes only into Shared folders that a person has confirmed once, and the stored Autodesk tokens are encrypted with AES-256."],
  result="",
  thumb="img/wip-to-shared.png",
  media=[('img', 'img/wip-to-shared-jobs.png', 'Copy jobs in Autodesk Docs', ''),
   ('img', 'img/wip-to-shared-folders.png', 'Suggested WIP and Shared folder pairs', ''),
   ('img', 'img/wip-to-shared-preview.png', 'Model versions before copying', ''),
   ('img', 'img/wip-to-shared-publish.png', 'Publication check', ''),
   ('img', 'img/wip-to-shared-weekly.png', 'Weekly schedule', ''),
   ('img', 'img/wip-to-shared-done.png', 'Copy results', ''),
   ('img', 'img/wip-to-shared-history.png', 'Previous runs', '')]),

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
  media=[]),

dict(slug="cloud-revisions", title="Cloud Revisions", tag="Revit add-in", cats="revit data",
  card="Lists every revision cloud in a Revit model with its sheet and revision details, and exports the list to Excel or an offline dashboard.",
  head="A list of every revision cloud in a Revit model, exported to Excel or HTML.",
  stack=["C#", "Revit API 2023 to 2027", ".NET Framework 4.8 / .NET 8 / .NET 10", "dependency-free Excel and HTML"],
  body=["<strong>Cloud Revisions</strong> is a Revit add-in that lists every revision cloud in the open model with its view, its sheet and its full revision details: sequence, number, date, description, whether it has been issued, and by and to whom. It exports a formatted Excel workbook or a single-file HTML dashboard with filters that behave like those in Power BI.",
        "Revision clouds are annotations on the drawings, and Autodesk's online data services expose them only partly or not at all, so the data is read directly in Revit.",
        "Neither export requires Excel, an online service or internet access. The add-in writes both files itself, so they also work on restricted company networks. All functions are available in one panel on a dedicated Revit tab, in German or English."],
  result="",
  media=[]),

dict(slug="revit-transmitter", title="Revit-Transmitter", tag="Revit · model issue", cats="revit",
  card="Prepares Revit models for issue: detaches them with worksets kept or removed, purges unused elements and saves clean copies.",
  head="A Revit add-in that prepares models for issue.",
  stack=["C#", "Revit API", "WPF"],
  body=["<strong>Revit-Transmitter</strong> is a Revit add-in that prepares models for issue. It detaches a model with its worksets kept or removed, purges unused elements and saves a clean copy to a chosen folder. Linked Revit models can be selected and are transmitted together with the model.",
        "The views and sheets to keep are chosen in the same window: all views, only the views placed on sheets, or the views on sheets together with selected views. Alternatively, all sheets are removed and only chosen views are kept."],
  result="",
  note="The gallery shows the original Revit interface from the project archive.",
  thumb="img/revit-transmitter.png",
  media=[("img","img/revit-transmitter.png","View selection and output settings","Still from the documented Revit workflow."),
         ("video","video/revit-transmitter.mp4","A model prepared for issue","Demonstrated on a generic sample model.")]),

dict(slug="worksets-manager", title="Worksets Manager", tag="Revit · worksets", cats="revit",
  card="Creates standard worksets from Excel or by UniFormat code, then assigns every element to the right one.",
  head="A Revit add-in that creates worksets and assigns elements to them.",
  stack=["C#", "Revit API", "WPF", "Excel interop"],
  body=["<strong>Worksets Manager</strong> is a Revit add-in that sets up the worksets of a model and assigns every element to the right one. Standard worksets are created from an Excel list, with their descriptions, or by UniFormat code.",
        "A second window lists the element types of the model by category, each with a choice of workset, and assigns them in one step, either per type or for whole categories."],
  result="",
  note="The gallery shows the original Revit interface from the project archive.",
  thumb="img/worksets-manager.png",
  media=[("img","img/worksets-manager.png","Workset names and assignment rules","Still from the documented Revit workflow."),
         ("video","video/worksets-manager.mp4","Worksets created and assigned","Demonstrated on a generic sample model.")]),

dict(slug="auto-joiner", title="Auto Joiner", tag="Revit · geometry", cats="revit",
  card="Joins or unjoins every overlapping element of the chosen categories in one pass, so that walls, floors and beams meet cleanly.",
  head="A Revit add-in that joins and unjoins overlapping elements in bulk.",
  stack=["C#", "Revit API", "WPF"],
  body=["<strong>Auto Joiner</strong> is a Revit add-in that joins the geometry of every overlapping pair of elements from two chosen categories in one pass, for example walls with floors or beams with columns, so that they meet cleanly.",
        "The elements can be limited to chosen levels and types. The same window removes the joins again, or switches the join order, which decides which of the two elements cuts the other."],
  result="",
  note="The gallery shows the original Revit interface from the project archive.",
  thumb="img/auto-joiner.png",
  media=[("video","video/auto-joiner.mp4","Elements joined in bulk","Demonstrated on a generic sample model."),
         ("imgn","img/image54.png","The Auto Joiner window","Two categories, levels and types, and the Join, Unjoin and Switch Join commands.")]),

dict(slug="transfer-types", title="Transfer Types", tag="Revit · types and families", cats="revit",
  card="Copies types and families from the open model into other Revit projects in bulk, with the projects chosen from a folder.",
  head="A Revit add-in that copies types and families between projects.",
  stack=["C#", "Revit API", "WPF"],
  body=["<strong>Transfer Types</strong> is a Revit add-in that copies types and families from the open model into other Revit projects in bulk. The projects are chosen from a folder, and the types are ticked in a tree of all categories and families, as whole categories or one by one.",
        "One command then copies the ticked types into every chosen project."],
  result="",
  note="The gallery shows the original Revit interface from the project archive.",
  thumb="img/transfer-types.png",
  media=[("img","img/transfer-types.png","Family and type selection","Still from the documented Revit workflow."),
         ("video","video/transfer-types.mp4","Types copied between projects","Demonstrated on a generic sample model.")]),

dict(slug="bim-analytics", title="BIM Project Health", tag="Offline dashboard · BIM analytics", cats="data",
  card="Review model checks, clashes and issues across projects in one offline dashboard.",
  head="Model health, clashes and issues in one offline dashboard.",
  stack=["HTML", "JavaScript", "Python", "Power BI", "BIM 360 / ACC"],
  body=["<strong>BIM Project Health</strong> brings data from 52 Power BI files into one HTML file. The dashboard covers 376 Revit models. Open it locally in a browser and select a project to see its model checks, clashes, issues and account activity.",
        "The project selector carries across the dashboard. A coordinator can move from a change in the clash count to the discipline pairs behind it, then check the open issues for the same project."],
  result="",
  media=[]),

dict(slug="panel-generator", title="Panel Generator", tag="Revit · curtain walls", cats="revit",
  card="Creates and edits the panels of a curtain wall facade, with a 3D preview of each new panel type.",
  head="A Revit add-in that creates and edits curtain wall panels.",
  stack=["C#", "Revit API", "adaptive families"],
  body=["<strong>Panel Generator</strong> is a Revit add-in that creates and edits the panels of a curtain wall facade. A new panel type is based on an existing type, previewed in 3D in the add-in window and named before it is created.",
        "It is one of four add-ins for curtain wall facades, together with <a href=\"panel-scheduler.html\">Panel Scheduler</a>, <a href=\"panel-drawings.html\">Panel Drawings</a> and <a href=\"panel-tagger.html\">Panel Tagger</a>."],
  result="",
  note="The gallery shows the original Revit interface from the project archive.",
  thumb="img/panel-generator.png",
  media=[("img","img/image55.jpeg","The Panel Generator window","A base type, the 3D preview and the name of the new type.")]),

dict(slug="panel-scheduler", title="Panel Scheduler", tag="Revit · curtain walls", cats="revit",
  card="Builds the schedules of curtain wall panels for named groups of panel types, as Revit schedules and Excel files.",
  head="A Revit add-in that builds and exports curtain panel schedules.",
  stack=["C#", "Revit API"],
  body=["<strong>Panel Scheduler</strong> is a Revit add-in that builds the panel schedules of a curtain wall facade. Panel types are collected into named groups, and each group is generated as a Revit schedule, an Excel file, or both.",
        "It is one of four add-ins for curtain wall facades, together with <a href=\"panel-generator.html\">Panel Generator</a>, <a href=\"panel-drawings.html\">Panel Drawings</a> and <a href=\"panel-tagger.html\">Panel Tagger</a>."],
  result="",
  note="The gallery shows the original Revit interface from the project archive.",
  thumb="img/panel-scheduler.png",
  media=[("imgn","img/image56.jpeg","The Panel Scheduler window","Panel types in a named group, with the Excel export and the Revit schedule switched on.")]),

dict(slug="panel-drawings", title="Panel Drawings", tag="Revit · curtain walls", cats="revit",
  card="Creates a separate view for every curtain wall panel type, with tags and dimensions.",
  head="A Revit add-in that creates a view of every curtain panel type.",
  stack=["C#", "Revit API"],
  body=["<strong>Panel Drawings</strong> is a Revit add-in that creates a separate view for every panel type of a curtain wall facade. The part of the facade is set by two horizontal and two vertical grid lines and by the levels to include, and the views can receive tags of a chosen type and dimensions.",
        "It is one of four add-ins for curtain wall facades, together with <a href=\"panel-generator.html\">Panel Generator</a>, <a href=\"panel-scheduler.html\">Panel Scheduler</a> and <a href=\"panel-tagger.html\">Panel Tagger</a>."],
  result="",
  note="The gallery shows the original Revit interface from the project archive.",
  thumb="img/panel-drawings.png",
  media=[("imgn","img/image57.jpeg","The Panel Drawings window","Grid lines, levels, the tag type and the dimension option.")]),

dict(slug="panel-tagger", title="Panel Tagger", tag="Revit · curtain walls", cats="revit",
  card="Tags and dimensions the curtain wall panels of a chosen level in one step.",
  head="A Revit add-in that tags and dimensions curtain wall panels.",
  stack=["C#", "Revit API"],
  body=["<strong>Panel Tagger</strong> is a Revit add-in that tags and dimensions the panels of a curtain wall facade automatically. A level is chosen, and the panels on it are tagged and dimensioned in one step.",
        "It is one of four add-ins for curtain wall facades, together with <a href=\"panel-generator.html\">Panel Generator</a>, <a href=\"panel-scheduler.html\">Panel Scheduler</a> and <a href=\"panel-drawings.html\">Panel Drawings</a>."],
  result="",
  note="The gallery shows the original Revit interface from the project archive.",
  thumb="img/panel-tagger.png",
  media=[("img","img/image58.jpeg","Tagged and dimensioned panels","Panel tags and dimensions on a plan, with the Panel Tagger window.")]),
]


P.extend([
    {'slug': 'clear-height',
     'title': 'Clear Height',
     'tag': 'Revit · room checks',
     'cats': 'revit',
     'card': 'Finds rooms where beams, ceilings or services leave less clear height than required.',
     'head': 'Measure the gap between the floor and the lowest obstruction.',
     'stack': ['C#', 'Revit API', 'WPF'],
     'body': ['A room can meet its target at the ceiling and still have a low point under a duct. Clear Height '
              'checks the structure, suspended ceilings and services in the open model and its loaded links.',
              'The results separate structural height from usable clearance. Review rooms below their target '
              'and preview the values before writing them into room parameters.'],
     'result': '',
     'media': [('imgn', 'img/clear-height-rooms.png', 'Room selection and height targets', ''),
               ('imgn', 'img/clear-height-measure.png', 'Clearance below ceilings and services', ''),
               ('imgn', 'img/clear-height-preview.png', 'Room parameters before the update', '')],
     'thumb': 'img/clear-height.png',
     'note': 'Developed for Sweco. The panels show sample data rendered outside Revit.'},
    {'slug': 'coordinate-check',
     'title': 'Coordinate Check',
     'tag': 'Revit · model coordination',
     'cats': 'revit data',
     'card': 'Checks the position of a Revit model and its links against the project coordinate target.',
     'head': 'Find a misplaced link before issuing the model.',
     'stack': ['C#', 'Revit API', 'WPF'],
     'body': ['Set the expected coordinates for the project, then compare the host and linked models in one '
              'panel. The results show which files need attention.',
              'Check the IFC settings alongside the model coordinates before sharing an export with another '
              'discipline.'],
     'result': '',
     'media': [('imgn', 'img/coordinate-check-target.png', 'Project coordinate target', ''),
               ('imgn', 'img/coordinate-check-links.png', 'Host and linked model coordinates', ''),
               ('imgn', 'img/coordinate-check-ifc.png', 'IFC coordinate checks', '')],
     'thumb': 'img/coordinate-check.png',
     'note': 'Developed for Sweco. The panels show sample data rendered outside Revit.'},
    {'slug': 'opening-requests',
     'title': 'Opening Requests',
     'tag': 'Revit · building services',
     'cats': 'revit clash',
     'card': 'Finds where services cross walls and floors and prepares openings for coordination.',
     'head': 'From a pipe crossing to a numbered opening request.',
     'stack': ['C#', 'Revit API', 'WPF'],
     'body': ['Opening Requests checks pipes, ducts, cable trays and conduits against building elements in the '
              'open model and its links. The sizing rules include insulation, clearance and rounding.',
              'Review the proposed openings, combine nearby crossings where appropriate and place numbered '
              'requests in the services model. Linked models stay read-only.'],
     'result': '',
     'media': [('imgn', 'img/opening-requests-rules.png', 'Sizing and clearance rules', ''),
               ('imgn', 'img/opening-requests-crossings.png', 'Service crossings and proposed openings', ''),
               ('imgn', 'img/opening-requests-review.png', 'Details of a requested opening', '')],
     'thumb': 'img/opening-requests.png',
     'note': 'Developed for Sweco. The panels show sample data rendered outside Revit.'},
    {'slug': 'parameter-standard',
     'title': 'Parameter Standard',
     'tag': 'Revit · model data',
     'cats': 'revit data',
     'card': 'Compares shared parameters in projects and families with the office standard.',
     'head': 'Find parameters that have the right name and the wrong identity.',
     'stack': ['C#', 'Revit API', 'WPF'],
     'body': ['Revit identifies a shared parameter by its GUID. Two parameters can have the same visible name '
              'and still behave differently in a schedule or tag.',
              'The add-in compares parameter definitions and template bindings, including categories and type '
              'or instance settings. A preview shows which changes would be applied.'],
     'result': '',
     'media': [('imgn', 'img/parameter-standard-project.png', 'Project parameter sources', ''),
               ('imgn', 'img/parameter-standard-check.png', 'Shared parameter check', ''),
               ('imgn', 'img/parameter-standard-preview.png', 'Proposed corrections', '')],
     'thumb': 'img/parameter-standard.png',
     'note': 'Developed for Sweco. The panels show sample data rendered outside Revit.'},
    {'slug': 'schema-link',
     'title': 'Schema Link',
     'tag': 'Revit · building services',
     'cats': 'revit data',
     'card': 'Keeps values on schematic symbols in sync with their 3D counterparts.',
     'head': 'Match the symbols on a schematic to the objects in the model.',
     'stack': ['C#', 'Revit API', 'WPF'],
     'body': ['Pair a symbol with a model element by a common key, such as its mark, or store the pairing on '
              'the symbol. Select the values to copy from the model.',
              'A check lists missing partners, duplicate keys and values that cannot be written. Review the '
              'proposed changes before updating the schematic in one undoable step.'],
     'result': '',
     'media': [('imgn', 'img/schema-link-mapping.png', 'Parameter mappings', ''),
               ('imgn', 'img/schema-link-check.png', 'Matching 2D symbols to 3D elements', ''),
               ('imgn', 'img/schema-link-applied.png', 'Schematic update results', '')],
     'thumb': 'img/schema-link.png',
     'note': 'Developed for Sweco. The panels show sample data rendered outside Revit.'},
    {'slug': 'view-sheet-standard',
     'title': 'View and Sheet Standard',
     'tag': 'Revit · documentation',
     'cats': 'revit',
     'card': 'Checks views, sheets, scope boxes and templates against office rules.',
     'head': 'Review drawing standards before issuing a set.',
     'stack': ['C#', 'Revit API', 'WPF'],
     'body': ['The panel checks how views and sheets are organised in the project browser. It also checks view '
              'templates and scope boxes against the chosen rules.',
              'Review the affected views or sheets and preview corrections before applying them to the '
              'project.'],
     'result': '',
     'media': [('imgn', 'img/view-sheet-standard-views.png', 'Browser organisation for views', ''),
               ('imgn', 'img/view-sheet-standard-templates.png', 'View template checks', ''),
               ('imgn', 'img/view-sheet-standard-sheets.png', 'Proposed sheet changes', '')],
     'thumb': 'img/view-sheet-standard.png',
     'note': 'Developed for Sweco. The panels show sample data rendered outside Revit.'},
    {'slug': 'workset-assistant',
     'title': 'Workset Assistant',
     'tag': 'Revit · worksharing',
     'cats': 'revit data',
     'card': 'Finds elements on the wrong workset and groups them by their intended destination.',
     'head': 'Review workset changes before moving elements.',
     'stack': ['C#', 'Revit API', 'WPF'],
     'body': ['Run the check across the model, in the active view or on a selection. The rule editor defines '
              'where each kind of element belongs.',
              'Review the proposed moves, create missing worksets and apply the changes in one undoable step. '
              'The report lists elements that could not be moved, including those borrowed by another user.'],
     'result': '',
     'media': [('imgn', 'img/workset-assistant-check.png', 'Elements grouped by target workset', ''),
               ('imgn', 'img/workset-assistant-moves.png', 'Reassignment results', ''),
               ('img', 'img/workset-assistant-rules.png', 'Workset rule editor', '')],
     'thumb': 'img/workset-assistant.png',
     'note': 'Developed for Sweco. The panels show sample data rendered outside Revit.'},
    {'slug': 'sheet-bulk-export',
     'title': 'Sheet Bulk Export',
     'tag': 'Desktop · Revit sheets',
     'cats': 'revit cloud',
     'card': 'Checks sheets across several Revit models and exports selected sets to PDF and DWG.',
     'head': 'Prepare a drawing issue across several models.',
     'stack': ['C#', 'WPF', 'Revit API', 'Autodesk Platform Services'],
     'body': ['Select models on a drive or in Autodesk Docs. Choose all sheets, a saved set or a sheet number '
              'pattern. The preflight check can flag problems with links, images, view templates and title '
              'blocks.',
              'The PDF task can produce one file per sheet or per model. The DWG task uses a saved export '
              'setup and can apply a client layer table.',
              'Sheet Bulk Export is a separate companion to <a href="bim-batch.html#sheet-bulk-export">BIM '
              'Batch</a>.'],
     'result': '',
     'media': SHEET_EXPORT,
     'note': 'Developed for Sweco. These previews use sample data.'},
    {'slug': 'draftpraxis',
     'title': 'Draftpraxis',
     'tag': 'Revit · local AI',
     'cats': 'revit ai',
     'card': 'Learns a designer’s drafting choices and proposes repeatable tasks for review in Revit.',
     'head': 'A drafting assistant that learns how you document a model.',
     'stack': ['Revit API', 'C#', 'Python', 'Local AI'],
     'body': ['Draftpraxis reads a local history of Revit edits. It can pick up individual choices, such as '
              'where a tag sits, and repeated sequences, such as placing, numbering and tagging a door.',
              'The designer can correct a learned value or review the steps in a proposed plan. Changes '
              'require confirmation. Draftpraxis then reads the result back from Revit and reports any '
              'differences.'],
     'result': '',
     'media': [('img',
                'img/draftpraxis-tasks.png',
                'Drafting tasks and repeated sequences',
                'The local test project supplies the example history. Revit is disconnected.'),
               ('img', 'img/draftpraxis-sequence.png', 'Reviewing a repeated drafting sequence', '')]},
    {'slug': 'speckle-viewer',
     'title': 'Speckle Viewer',
     'tag': 'Speckle · web app',
     'cats': 'ai cloud',
     'card': 'Opens a Speckle model in the browser with a room list, camera controls and section tools.',
     'head': 'Move from a room name to its location in the model.',
     'stack': ['TypeScript', 'React', 'Speckle Viewer', 'Gemini'],
     'body': ['The viewer collects rooms and spaces from the loaded model. Pick a room in the list to select '
              'it in 3D, switch to a standard view or inspect a section.',
              'An optional AI tool takes the current view and a written instruction. The viewer has a separate '
              'settings dialog for the API key.'],
     'result': '',
     'media': [('img',
                'img/speckle-viewer-model.png',
                'Model navigation and room list',
                'A local test model with four sample rooms.'),
               ('img', 'img/speckle-viewer-connect.png', 'Connecting to Speckle', ''),
               ('img', 'img/speckle-viewer-settings.png', 'Optional AI settings', '')]},
    {'slug': 'bimplusai',
     'title': 'BIMplusAI',
     'tag': 'Web · community',
     'cats': 'cloud',
     'card': 'A community for BIM developers, currently under construction.',
     'head': 'A place for people who build BIM tools.',
     'stack': ['Next.js', 'TypeScript', 'Cloudflare'],
     'body': ['I’m building <a href="https://bimplusai.com/">BIMplusAI</a> for developers who work with '
              'building models. The public page introduces the community and provides a way to get in touch '
              'while the platform is under construction.'],
     'result': '',
     'media': [('img',
                'img/bimplusai-desktop.png',
                'BIMplusAI on desktop',
                'The public site is under construction.'),
               ('imgn', 'img/bimplusai-mobile.png', 'BIMplusAI on mobile', '')]},
])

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
'revit-transmitter': [
 'Detaches the model with its worksets kept or removed',
 'Purges unused elements and saves a clean copy to a chosen folder',
 'Transmits selected linked Revit models together with the model',
 'Keeps all views, only the views on sheets, or the views on sheets with selected views; or removes all sheets and keeps chosen views'],
'worksets-manager': [
 'Standard worksets with their descriptions created from an Excel list',
 'Element types listed by category, each with a choice of workset',
 'Assignment per type or for whole categories, in one step'],
'auto-joiner': [
 'Joins every overlapping pair of elements from two chosen categories',
 'Limits the elements to chosen levels and types',
 'Removes joins, or switches the join order, in the same way'],
'transfer-types': [
 'Tree of every category, family and type in the open model, ticked as whole categories or one by one',
 'Target projects chosen from a folder',
 'The ticked types copied into every chosen project in one run'],
'bim-analytics': [
 'Review model checks by project, discipline and model',
 'Compare clashes by report date, discipline pair and test',
 'Track open issues in BIM 360 and ACC',
 'Review account activity, project sizes and model opening times',
 'Open the self-contained HTML file offline without a Power BI installation'],
'clash-assist': [
 'Obstacles: beams, columns, floors, walls, other pipes and ducts, fittings and equipment, and optionally further structural and MEP categories, in the open model and in loaded links',
 'A clearance around every obstacle, 50 mm by default',
 'Scope: the active view, the selected pipes and ducts, or the elements named in a Navisworks XML clash report',
 'Bypass up, down or sideways with 45 or 90 degree fittings from the routing preferences; sloped lines move only sideways by default',
 'Several clashes along one pipe or duct that a single bypass clears are shown as one row',
 'Selecting a row selects the elements, also in a link, zooms to the overlap and draws the bypass in the panel',
 'Each bypass is built as a trial and checked; a failed fitting or a new clash rolls it back',
 'Pipes and ducts that pass through a wall or slab are reported as needing an opening',
 'Pinned elements, elements in groups and elements owned by other users are never changed',
 'Clash list saved as an Excel file',
 'Docked panel in German and English'],
'mep-connect': [
 'Connections in line, with an offset, at a corner, up or down to another level, and with a change of size',
 'Fittings from the routing preferences of the pipe or duct type',
 'Ends picked close to the open end, or taken from two selected elements',
 'Plan view and elevation of the route with lengths and a list of checks',
 'Optional trial build by Revit that lists the fittings actually placed',
 'One step that Undo reverses; the two ends and all other elements stay unchanged',
 'A refused case names its reason, for example a sideways miss of a few millimetres',
 'Docked panel in German and English'],
'value-harmonizer': [
 'Reference lists from Excel, CSV or JSON in three layouts: one row per allowed value with its synonyms, one column per list, or a table of old and new values',
 'A list built from the model: the spellings of a parameter are grouped, and the correct spelling is chosen for each group',
 'One parameter with one list, or every list of a file with the parameters it names, in one run',
 'Scope: the whole model, the active view, the selection or one workset, optionally limited to categories',
 'Matching rules from the surest: equal apart from case, spaces and umlaut spellings (99 %), a synonym (98 %), other separators (96 %), the same number with or without its unit (96 %), another word order (90 %) and similar spellings',
 'Approval per value, per element or in bulk, with a choice by hand where the list has no clear answer',
 'Workshared elements are borrowed before writing; elements of other users are reported',
 'One undo step and an Excel log of every change',
 'Docked panel in German and English'],
'parameter-transfer': [
 'Sources: the room, MEP space or area an element lies in, in the open model or in a link; its level; its host; the element itself or its type',
 'Targets: floors, ceilings, walls, doors and windows, furniture and equipment, ducts, pipes, cable trays, conduits, rooms and MEP spaces',
 "Presets, and the user's own rule sets, which can be copied, imported and exported",
 'Preview with the number of values to write and the elements that are skipped, with the reason',
 'Options per rule, for example which room a floor takes, how an element under several rooms is handled, and which room a door takes',
 'One step that Undo reverses; the report can be saved as Excel',
 'Never writes into links and never dissolves groups; writes only project and shared parameters',
 'Docked panel in German and English'],
'component-catalog': [
 'Four steps in one docked panel: define the catalog, build the matrix, write the codes and export',
 'Attributes, code pattern and code parameter defined per category',
 'Matrix of the distinct combinations with their counts; each catalog type can be selected in Revit',
 'Stable codes: the register is kept in the model, and new combinations take the next free number',
 'Codes renamed, merged and split by hand',
 'Codes written into the elements in one step that Undo reverses',
 'Excel and PDF export of every category, written by the add-in itself without third-party libraries',
 'Curtain walls, stacked walls and in-place families without layers are listed as notes',
 'German and English'],
'legend-builder': [
 'Vector elements only: legend components, 2D family instances, detail lines, filled regions and text',
 'Legends of family and system types, MEP systems in their colours, line styles, filled regions, 2D symbols and materials',
 'For the whole model, for one view, or one legend per sheet, placed on the sheet',
 'Preview first; rows that Revit refuses are listed with the reason',
 'Legends made by the add-in are updated in place, with new, changed, removed and kept rows',
 'Layout profiles with a profile editor',
 'One undo step per run; docked panel in German and English'],
'linked-callouts': [
 'Callout views and reference callouts of linked floor, ceiling, structural and area plans',
 'Each host plan mapped to one linked plan, proposed by level and name',
 'Only references whose linked view is on a sheet, unless references to views on no sheet are included',
 'Optional section marks, elevation marks, and callouts in sections and elevations',
 "Optional switch of the link display to By Linked View (Revit 2024 and later), so that Revit also shows the linked plan's text, tags and dimensions",
 "Drawn with the add-in's own line style, text type and selection filter, so that the drawing can be styled or hidden as a whole",
 'Updates move, renumber, add and remove the drawn references in place',
 'The linked model is only read; one undo step per run'],
'group-membership': [
 'Group name written into a shared parameter; nested groups with the outer and the inner name',
 'No value on elements outside groups',
 'Scope: the whole model or the current view',
 'Preview with the number of values to set, change and remove',
 'Elements owned by other users in a workshared model are skipped and listed',
 'Optional view filter that colours the elements in groups',
 'Selection of the elements outside groups, of the members of selected groups, or of the topmost groups',
 'List of the group types with their instance counts',
 'Docked panel in German and English'],
'handover-cleanup': [
 'Reusable profiles that decide what is removed and what is kept',
 'Working views removed by view group; views placed on kept sheets are protected',
 'Sheets and schedules that are not delivered are removed',
 'Revit links, CAD files, images and point clouds detached',
 'Unused content purged',
 'Preview with counts before anything changes',
 'The original model is never changed; the clean copy is saved separately',
 'HTML and Excel report of what was removed, what was kept and why',
 'Several closed models in one run, after a dry run that previews each',
 'Docked panel in German and English'],
'wip-to-shared': [
 'Mappings from WIP folders to Shared folders with a file pattern, also proposed from the folder standard',
 'Preview of each model: new version, copy, waiting, skipped or up to date',
 'Optional publishing without links before copying',
 'Runs on demand, weekly on chosen days, or every few hours',
 'Pickers for the Autodesk Docs project and its folders',
 'Never deletes, renames or moves files; writes only into folders a person has confirmed once',
 'Run history with a report for each run',
 'Autodesk tokens stored encrypted with AES-256',
 'Interface in German and English'],
'panel-generator': [
 'New panel types based on an existing type',
 '3D preview of the panel in the add-in window',
 'Creates and edits the panels across the facade'],
'panel-scheduler': [
 'Panel types collected into named groups',
 'A Revit schedule and an Excel file per group, each optional'],
'panel-drawings': [
 'One view per panel type',
 'The part of the facade set by two horizontal and two vertical grid lines and the chosen levels',
 'Optional tags of a chosen type, and dimensions'],
'panel-tagger': [
 'Tags every panel on the chosen level',
 'Adds the dimensions in the same step']}

# Plain explanations of the technical words used on the project pages. A page lists only the
# terms that appear in its own text, in this order.
GLOSSARY = [
 ("BIM", r"\bBIM\b", "Building Information Modelling: designing a building as a shared 3D model that also holds data about every part, instead of separate drawings."),
 ("Revit", r"\bRevit\b", "Autodesk's main software for designing buildings as BIM models. It is widely used by architects and engineers."),
 ("Navisworks", r"\bNavisworks\b", "Autodesk software that combines the models of all disciplines into one and checks them for clashes."),
 ("Add-in", r"\badd-ins?\b", "A small program that runs inside another program, here inside Revit or Navisworks, and adds new buttons and features to it."),
 ("Family", r"\bfamil(y|ies)\b", "A reusable Revit component, such as a door, a window, a chair or a light fitting."),
 ("Group", r"\b(in|outside|selected|nested|dissolves) groups\b|\bgroups are never dissolved\b", "A set of Revit elements that is placed and edited as one unit, such as a typical flat or bathroom."),
 ("Shared parameter", r"\bshared parameters?\b", "A parameter defined in a shared file, so that the same parameter can be used in many projects and families and appears in schedules and tags."),
 ("Sheet", r"\bsheets?\b", "A drawing page in Revit, ready to print or send out."),
 ("Workset", r"\bworksets?\b", "A part of a shared Revit model that one team member can edit while others work on the rest."),
 ("Workshared model", r"\b[Ww]orkshared\b", "A Revit model that several people edit at the same time, each saving their changes to a central copy."),
 ("Linked model", r"\b[Ll]inked (architect's |Revit )?models?\b", "A model from another file, often from another team, shown inside the current model for reference but kept separate from it."),
 ("Host", r"\bhost(s|ed)?\b", "The element or model that another one belongs to, such as the wall that holds a door, or the model in which a linked model is shown."),
 ("Schedule", r"\b(panel|Revit) schedules?\b|\bschedules keep\b|\band schedules\b", "A table in Revit that lists elements and their data, for example every door with its size."),
 ("View filter", r"\bview filters?\b", "A rule in a Revit view that hides or colours the elements that meet a condition."),
 ("Curtain wall", r"\bcurtain (wall|panel)s?\b", "A building facade made of glass and frame panels hung on the structure, as on most office towers."),
 ("Clash", r"\bclash(es)?\b", "A place where two parts of a building model collide, for example a pipe running through a beam."),
 ("MEP", r"\bMEP\b", "Mechanical, electrical and plumbing: the building services, such as pipes, ducts and cable trays."),
 ("Routing preferences", r"\brouting preferences\b", "The settings of a pipe or duct type that decide which fittings Revit uses at bends, junctions and changes of size."),
 ("Fitting", r"\bfittings?\b", "A part that joins pipes or ducts, such as an elbow, a tee or a reducer."),
 ("Legend", r"\blegends?\b", "A Revit view that explains the symbols, line styles and materials used in a set of drawings."),
 ("Callout", r"\bcallouts?\b", "A marked area on a plan that refers to a more detailed drawing of that area, labelled with the detail and sheet number."),
 ("Section and elevation marks", r"\b([Ss]ection|[Ee]levation) marks?\b", "Symbols on a plan that show where a section is cut or from where an elevation is seen, labelled with the view and sheet number."),
 ("By Linked View", r"By Linked View", "A Revit setting that shows a linked model as it appears in one of its own views, with that view's text, tags and dimensions."),
 ("U-value", r"\bU-value\b", "A measure of how much heat passes through a wall, floor or roof. A lower value means better insulation."),
 ("Purge", r"\bpurg(e|es|ed|ing)\b", "The Revit command that deletes unused families, types and materials from a model."),
 ("Point cloud", r"\bpoint clouds?\b", "A 3D scan of an existing building, made of millions of measured points."),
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

# Current product galleries. Each entry replaces the media for its project.
MEDIA = {'bim-batch': [('img',
                'img/bim-batch-jobs.png',
                'A weekly job',
                'Models from ACC, the Revit version each one opens in, and the tasks to run. Sample data.'),
               ('img', 'img/bim-batch-models.png', 'Choosing models in Autodesk Docs', ''),
               ('img', 'img/bim-batch-tasks.png', 'Seven tasks, one pass', ''),
               ('img', 'img/bim-batch-check.png', 'Model check configuration', ''),
               ('img', 'img/bim-batch-ifc.png', 'IFC export settings', ''),
               ('img', 'img/bim-batch-nwc.png', 'Navisworks export settings', ''),
               ('img', 'img/bim-batch-pdf.png', 'PDF export of the sheets', ''),
               ('img', 'img/bim-batch-dwg.png', 'DWG export for sheets', ''),
               ('img', 'img/bim-batch-reports.png', 'Model health and change reports', ''),
               ('img', 'img/bim-batch-changes.png', 'Change report settings', ''),
               ('img', 'img/bim-batch-schedule.png', 'Output, history, Teams and the weekly schedule', ''),
               ('img', 'img/bim-batch-upload.png', 'Upload destination in Autodesk Docs', ''),
               ('img', 'img/bim-batch-running.png', 'Progress during a batch run', ''),
               ('img',
                'img/bim-batch-results.png',
                'Results per model and task',
                'Skipped models state why they were skipped; failures state what needs to be corrected.')],
 'aps-raumbuch': [('img',
                   'img/raumbuch-dashboard.jpg',
                   'The room book dashboard',
                   'One offline HTML file. Rendered from the real template with sample data.'),
                  ('imgn',
                   'img/raumbuch-panel.png',
                   'The Revit add-in panel',
                   'Model status, the three steps, export formats and settings.'),
                  ('img',
                   'img/raumbuch-excel.png',
                   'Excel export',
                   'Rooms with their furniture grouped under each room.'),
                  ('img',
                   'img/raumbuch-pdf-room.png',
                   'PDF: one page per room',
                   'General data, the room plan and the furniture list.'),
                  ('img',
                   'img/raumbuch-web-login.png',
                   'Web app: sign in or open IFC',
                   'Autodesk sign-in for ACC, or IFC files with no login.'),
                  ('img',
                   'img/raumbuch-web-ifc.png',
                   'Web app: an IFC model',
                   'The model, the plan panel and the room table side by side.'),
                  ('img',
                   'img/raumbuch-web-room.png',
                   'Web app: a selected room',
                   'Shown from above with its furniture.'),
                  ('img',
                   'img/raumbuch-web-settings.png',
                   'Web app: settings',
                   'Which room parameters and furniture categories go into the exports.'),
                  ('img', 'img/raumbuch-web-project.png', 'Overview of the sample project', ''),
                  ('img', 'img/raumbuch-web-rooms.png', 'Room register', ''),
                  ('img', 'img/raumbuch-web-doors.png', 'Door register', ''),
                  ('img', 'img/raumbuch-web-checks.png', 'Project data checks', ''),
                  ('img', 'img/raumbuch-web-save.png', 'Saving the room book', ''),
                  ('img', 'img/raumbuch-export-dialog.png', 'Export options in the Revit add-in', '')],
 'clash-management': [('img', 'img/clash-organizer-zones.png', 'Zones', ''),
                      ('img', 'img/clash-organizer-transfer.png', 'Status transfer', ''),
                      ('img',
                       'img/clash-organizer-report.png',
                       'Results after grouping clashes by zone',
                       ''),
                      ('img', 'img/clash-organizer-cleanup.png', 'Clean up', ''),
                      ('img', 'img/clash-organizer-logo.png', 'The Clash Organizer mark', '')],
 'clash-matrix': [('img', 'img/clash-matrix-editor.jpg', 'The matrix editor', ''),
                  ('img', 'img/clash-matrix-tests.jpg', 'The clash tests a rule set produces', ''),
                  ('img',
                   'img/clash-matrix-example-report.jpg',
                   'Clash Matrix report',
                   'The exported HTML report for the example building includes both discipline and group '
                   'matrices.')],
 'speckle-llm': [('img',
                  'img/askbim-ifc-check.png',
                  'Checking door fire ratings in an IFC file',
                  'Light terminal view of an actual AskBIM run on the sample tower. Two of the three doors '
                  'fail the rule and one BCF topic records both findings.'),
                 ('img', 'img/askbim-01-index.png', 'Indexing the 27 elements in Tower A', ''),
                 ('img',
                  'img/askbim-02-query.png',
                  'Finding doors with missing fire ratings by level',
                  'Recorded AI session using sample data.'),
                 ('img',
                  'img/askbim-03-query-de.png',
                  'A question about fire ratings in German',
                  'Recorded AI session using sample data.'),
                 ('img',
                  'img/askbim-04-extract.png',
                  'Proposed checks from the sample specification',
                  'Recorded AI session using sample data.'),
                 ('img', 'img/askbim-05-check.png', 'Curtain panel and door check results', ''),
                 ('img',
                  'img/askbim-06-ask.png',
                  'A question about one door in two languages',
                  'Recorded AI session using sample data.'),
                 ('img',
                  'img/askbim-08-ifc-query.png',
                  'Finding an unrated door by type and storey',
                  'Recorded AI session using sample data.'),
                 ('img', 'img/askbim-10-bcf.png', 'Reading the exported BCF topic', ''),
                 ('img', 'img/askbim-card.png', 'AskBIM wordmark and toolbar icon', '')],
 'boq-builder': [('imgn', 'img/boq-builder-set-up.png', 'Quantity and cost settings', ''),
                 ('imgn', 'img/boq-builder-suggestions.png', 'Suggested classifications', ''),
                 ('imgn', 'img/boq-builder-what-is-measured.png', 'Measurement rules', ''),
                 ('imgn', 'img/boq-builder-bill.png', 'Bill of quantities', ''),
                 ('imgn', 'img/boq-builder-cost-plan.png', 'Cost plan', ''),
                 ('imgn', 'img/boq-builder-export.png', 'Export formats and settings', '')],
 'acc-integrations': [('img',
                       'img/acc-backup-projects.png',
                       'Projects and weekly schedule',
                       'Sample data.'),
                      ('img', 'img/acc-backup-folders.png', 'Folder selection', ''),
                      ('img', 'img/acc-backup-running.png', 'A backup running', ''),
                      ('img', 'img/acc-backup-first-run.png', 'First start', ''),
                      ('imgn', 'img/acc-backup-settings.png', 'Settings', '')],
 'family-validation': [('img', 'img/family-validation-start.png', 'The launcher', ''),
                       ('img',
                        'img/family-validation-choose.png',
                        'Selecting families in Autodesk Docs',
                        ''),
                       ('img', 'img/family-validation-cloud.png', 'Cloud families ready for checking', ''),
                       ('img', 'img/family-validation-launcher.png', 'A finished check', ''),
                       ('img', 'img/family-validation-standards.png', 'The rules editor', ''),
                       ('img',
                        'img/family-validation-standards-problem.png',
                        'The rules editor refusing an invalid rule',
                        ''),
                       ('img', 'img/family-validation-upload.png', 'Upload results', ''),
                       ('img', 'img/family-validation-logo.png', 'The Family Validation mark', '')],
 'cloud-revisions': [('img', 'img/cloud-revisions-dashboard.jpg', 'The revision cloud dashboard', ''),
                     ('img', 'img/cloud-revisions-workbook.png', 'The Excel workbook', ''),
                     ('imgn', 'img/cloud-revisions-model.png', 'Revision settings in the open model', ''),
                     ('imgn', 'img/cloud-revisions-panel.png', 'The docked panel', ''),
                     ('img', 'img/cloud-revisions-logo.png', 'The Cloud Revisions mark', '')],
 'bim-analytics': [('img',
                    'img/bimperf-overview.jpg',
                    'BIM Project Health overview',
                    'The dashboard uses fictional projects and sample measurements.'),
                   ('img', 'img/bimperf-model-health-summary.jpg', 'Model checks by discipline', ''),
                   ('img', 'img/bimperf-model-detail.jpg', 'Model detail and family sizes', ''),
                   ('img', 'img/bimperf-issues.jpg', 'Issues by cause, company and status', ''),
                   ('img',
                    'img/bimperf-clash-detection.jpg',
                    'Clashes by discipline pair and report date',
                    ''),
                   ('img', 'img/bimperf-account.jpg', 'Account and project activity', '')]}
for _p in P:
    if _p['slug'] in MEDIA: _p['media'] = MEDIA[_p['slug']]
    _p['features'] = FEATURES.get(_p['slug'], [])
ORDER = [s for _, _, slugs in PLATFORMS for s in slugs]
assert sorted(ORDER) == sorted(p['slug'] for p in P), "each project needs exactly one place: one entry in PLATFORMS"
P.sort(key=lambda p: ORDER.index(p['slug']))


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
  related=["speckle-llm", "speckle-viewer"],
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
/* Base layout. Mahdy UI variables and components are bundled below. */
:root{--bg:#ffffff;--bg-alt:#fafafa;--card:#ffffff;--line:#e4e4e7;--line-strong:#d4d4d8;
--fg:#18181b;--fg-soft:#52525b;--fg-faint:#71717a;
--accent:#18181b;--accent-2:#52525b;--accent-hi:#e4e4e7;--on-accent:#ffffff;--accent-soft:#f4f4f5;--warm:#18181b;
--ink:#09090b;--ink-2:#18181b;--on-ink:#fafafa;--ink-soft:#a1a1aa;--ink-line:rgba(161,161,170,.16);
--charcoal:var(--ink);--on-charcoal:var(--on-ink);
--shadow:0 1px 2px rgba(9,9,11,.04),0 1px 3px rgba(9,9,11,.06);
--shadow-hi:0 12px 32px -12px rgba(9,9,11,.18),0 2px 6px rgba(9,9,11,.05);
--r:12px;--r-sm:8px;
--sans:MahdyInter,ui-sans-serif,system-ui,-apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;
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
/* cards */
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(310px,1fr));gap:24px}
.card{display:flex;flex-direction:column;border:1px solid var(--line);border-radius:var(--r);overflow:hidden;
background:var(--card);color:var(--fg);transition:transform .2s ease-out,box-shadow .2s ease-out,border-color .2s;box-shadow:var(--shadow)}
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
.gallery{display:grid;gap:42px;grid-template-columns:minmax(0,1fr)}
.gallery figure{min-width:0}
.gallery a:focus-visible{outline:2px solid var(--accent);outline-offset:4px}
.panel-gallery{grid-template-columns:repeat(auto-fit,minmax(min(100%,295px),1fr));gap:32px 22px;align-items:start}
.panel-gallery figure:not(.narrow){grid-column:1/-1}
@media(min-width:840px){.panel-gallery:has(figure:nth-child(3):not(.narrow)){grid-template-columns:repeat(2,minmax(0,1fr))}}
.panel-gallery figure.narrow{display:flex;flex-direction:column-reverse;align-items:center}
.panel-gallery figure.narrow a{max-width:100%}
.panel-gallery figure.narrow figcaption{margin:0 0 12px;width:min(100%,380px)}
.panel-gallery figure.narrow img{width:100%;height:auto}
@media(min-width:840px){
  .paired-gallery{grid-template-columns:repeat(2,minmax(0,1fr));gap:36px 26px;align-items:start}
  .paired-gallery figure:only-child,.paired-gallery figure:first-child:nth-last-child(odd){grid-column:1/-1}
}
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

# Bundle the light and dark themes for all routes. Keep project pages usable offline.
with open(os.path.join(SITE, "assets", "mahdy.css"), encoding="utf-8") as theme:
    CSS += theme.read()
with open(os.path.join(SITE, "assets", "workflow.html"), encoding="utf-8") as graphic:
    WORKFLOW = graphic.read()

CSS_VER = None  # set from the CSS content before writing

JS_THEME = """(function(){
var r=document.documentElement,t=document.getElementById('tt');
function apply(dark){
  r.setAttribute('data-theme',dark?'dark':'light');
  t.setAttribute('aria-pressed',String(dark));
  t.title=dark?'Switch to light mode':'Switch to dark mode';
}
apply(r.getAttribute('data-theme')==='dark');
t.addEventListener('click',function(){
  apply(r.getAttribute('data-theme')!=='dark');
  try{localStorage.setItem('theme',r.getAttribute('data-theme'))}catch(e){}
});})();"""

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
<script>try{{if(localStorage.getItem('theme')==='dark')document.documentElement.dataset.theme='dark'}}catch(e){{}}</script>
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
<link rel="icon" type="image/svg+xml" href="{root}assets/portfolio.svg?v=031">
<link rel="preload" href="{root}assets/inter.woff2" as="font" type="font/woff2" crossorigin>
{RSS_LINK}<link rel="stylesheet" href="{root}style.css?v={CSS_VER}">
{extra}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="nav"><div class="wrap">
  <a class="brand" href="{root}index.html"><span>{NAME}</span></a>
  <nav aria-label="Main">
    <a href="{root}index.html#work">Work</a>
{NOTES_NAV}    <a class="hide-sm" href="{root}index.html#experience">Experience</a>
    <a href="{root}index.html#about">About</a>
    <a class="cta" href="{root}index.html#contact">Contact</a>
  </nav>
  <button id="tt" type="button" aria-label="Dark mode">◐</button>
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
    <a class="btn" href="{LINKEDIN}" target="_blank" rel="noopener noreferrer">LinkedIn</a>
    <a class="btn" href="{GITHUB}" rel="noopener">GitHub</a>
  </div>
</div></div></section>
<footer><div class="wrap">
  <span>© 2026 {NAME} · Munich, Germany</span>
  <span>No trackers, no cookies.</span>
  <span class="byline"><a href="https://mohamedkmahdy.com/" target="_blank" rel="noopener noreferrer">mohamedkmahdy.com</a><span aria-hidden="true">·</span><a href="https://bimplusai.com/" target="_blank" rel="noopener noreferrer">bimplusai.com</a></span>
</div></footer>"""

def image_url(src):
    """Use one URL per screenshot revision for cards, gallery images and full-size links."""
    if not src.startswith("img/"):
        return src
    with open(os.path.join(SITE, src), "rb") as f:
        revision = hashlib.sha256(f.read()).hexdigest()[:12]
    return f"{src}?v={revision}"


# The card picture: the project's `thumb` if it has one, else its first screenshot, else its title.
def thumb_for(p):
    src = p.get('thumb') or next((s for kind, s, *_ in p['media'] if kind in ('img', 'imgn')), None)
    return f'<img src="{image_url(src)}" alt="" loading="lazy">' if src else f'<div class="glyph"><b>{p["title"]}</b></div>'

# ---------------------------------------------------------------- index
# Original line drawings in a 24-unit view box. Icons follow the active text colour.
PROJECT_ICONS = {
    'clear-height': 'M3 3H21 M3 21H21 M14 3V9H20V3 M8 6V18 M5 9L8 6L11 9 M5 15L8 18L11 15',
    'coordinate-check': 'M3 12H21M12 3V21M6 9A7 7 0 0 1 9 6 M15 6A7 7 0 0 1 18 9 M6 15A7 7 0 0 0 9 18 M15 18L17 20L22 15',
    'opening-requests': 'M8 9V3H3V21H8V14 M16 9V3H21V21H16V14 M5 11.5H19 M12 8.5L15 11.5L12 14.5',
    'parameter-standard': 'M3 4H21V10H3Z M3 14H9 M3 19H9 M9 4V10 M13 17L16 20L21 14',
    'schema-link': 'M3 3H10V10H3Z M14 17.5A3.5 3.5 0 1 0 21 17.5A3.5 3.5 0 1 0 14 17.5 M10 6.5H17.5V11 M6.5 13V17.5H11',
    'view-sheet-standard': 'M3 5H21V19H3Z M3 15H21 M15 15V19 M8 10L11 13L16 8',
    'workset-assistant': 'M3 8L12 3L21 8L12 13Z M3 12L12 17L21 12 M3 16L12 21L21 16',
    'sheet-bulk-export': 'M6 3H20V10 M6 3V18H12 M3 7V21H11 M10 7H16 M15 15H22 M19 12L22 15L19 18',
    'draftpraxis': 'M4 16L16 4Q18 2 20 4Q22 6 20 8L8 20L3 21Z M14 6L18 10 M13 20H21',
    'speckle-viewer': 'M3 7L12 2.5L21 7L12 11.5Z M3 7V17L12 21.5V11.5 M21 7V12 M17 16L21 14V18.5L17 20.5Z',
    'bimplusai': 'M3 4H8V9H3Z M11 4H16V9H11Z M3 12H8V17H3Z M12 14H21 M16.5 9.5V18.5',
    "interior-finishes": "M3 7L12 3L21 7V17L12 21L3 17Z M3 17L12 13L21 17 M12 3V13 M7 9V12",
    "boq-builder": "M5 3H15L19 7V21H5Z M8.5 8H12 M8.5 12H15.5 M8.5 16H10 M13 16H15.5",
    "mep-connect": "M3 6H10V13H3 M14 11H21V18H14 M10 4V15 M14 9V20 M10 7L14 12 M10 12L14 17",
    "clash-assist": "M3 16H8 M16 16H21 M10 13H14V20H10Z M3 11H6C8 11 8 5 12 5C16 5 16 11 18 11H21",
    "component-catalog": "M3 3H10V10H3Z M3 14H10V21H3Z M14 3H21V10H14Z M14 17.5H21M17.5 14V21",
    "panel-generator": "M3 4H17V20H3Z M10 4V20 M14 12H22 M18 8V16",
    "panel-drawings": "M3 3H21V18H3Z M7 14L11 7L16 14Z M6 21H18",
    "panel-scheduler": "M3 4H21V20H3Z M3 9H21 M3 14.5H21 M9 9V20",
    "panel-tagger": "M3 4H12L21 13L13 21L3 11Z M7 8A1 1 0 1 0 9 8A1 1 0 1 0 7 8",
    "auto-joiner": "M3 3H10V14H21V21H3Z M14 4V10H20 M14 10L21 3",
    "worksets-manager": "M3 7L12 3L21 7L12 11Z M3 12L12 16L21 12 M3 17L12 21L21 17",
    "value-harmonizer": "M3 5H8 M3 12H10 M3 19H7 M12 5H14 M12 19H14 M14 9H21 M14 15H21",
    "parameter-transfer": "M3 4H11V10H3Z M13 14H21V20H13Z M6 13V17H10 M14 7H18V11 M15 9L18 12L21 9",
    "group-membership": "M3 9V3H9 M15 3H21V9 M3 15V21H9 M15 21H21V15 M7 9H12V14H7Z M12 11H17V16H12",
    "legend-builder": "M3 3H8V8H3Z M3 16H8V21H3Z M13 5.5H21 M13 18.5H21 M3 12H8M13 12H18",
    "linked-callouts": "M10 16H8A6 6 0 1 1 14 10 M14 8H16A6 6 0 1 1 10 14 M8 12H16",
    "cloud-revisions": "M8 18H6C1 18 1 10 5 10C4 6 9 2 13 5C17 3 21 7 19 11Q23 12 21 16 M10 20L15 11L20 20Z",
    "family-validation": "M3 21V3H19V7H8V12H12 M10 17L14 21L21 12",
    "transfer-types": "M3 5H13V15H3Z M8 18V21H21V10H16 M8 10H19 M16 7L19 10L16 13",
    "handover-cleanup": "M4 3H14L19 8V11M4 3V21H11M14 3V8H19 M8 12H12 M13 17L16 20L21 14",
    "revit-transmitter": "M3 10L21 3L14 21L10 14Z M10 14L21 3",
    "acc-integrations": "M6 17C0.6 17 0.6 9 6.1 9C7 1.5 17 1.4 18 9C23.5 9 23.5 17 18 17 M12 11V21 M8.5 17.5L12 21L15.5 17.5",
    "bim-batch": "M3 7L12 3L21 7L12 11Z M3 11L12 15L16 13 M3 15L12 19 M16 16L21 19L16 22Z",
    "aps-raumbuch": "M3 20V4H21V20Z M3 12H10V4 M13 16V13 M17 16V8",
    "clash-matrix": "M3 3H9V9H15V15H21V21H3Z M3 9H9V21 M3 15H15V21",
    "wip-to-shared": "M8 17H6C1 17 1 9 6 9C7 2 16 2 17 9Q22 9 21 14 M11 17H21 M18 14L21 17L18 20",
    "clash-management": "M3 9V3H9 M15 3H21V9 M3 15V21H9 M15 21H21V15 M7 12L12 7L17 12L12 17Z",
    "speckle-llm": "M3 4H17Q21 4 21 8V13Q21 17 17 17H10L5 21V17H3Z M7 10.5H7.2 M12 10.5H12.2 M17 10.5H17.2",
    "bim-analytics": "M2 12H7L10 4L14 20L17 12H22"
}


def build_index():
    by_slug = {p["slug"]: p for p in P}

    def entry(slug):
        p = by_slug[slug]
        return f"""
        <a class="entry" href="projects/{slug}.html">
          <svg class="entry-icon" width="21" height="21" viewBox="0 0 24 24" fill="none"
               stroke="currentColor" stroke-width="1.75" stroke-linecap="round"
               stroke-linejoin="round" aria-hidden="true" focusable="false">
            <path d="{PROJECT_ICONS[slug]}"/>
          </svg>
          <span class="entry-title">{p['title']}</span>
          <span class="entry-arrow" aria-hidden="true">↗</span>
          <span class="entry-detail">{p['card']}</span>
          <span class="entry-screen">{thumb_for(p)}</span>
        </a>"""

    def platform(key, label, slugs):
        entries = "".join(entry(slug) for slug in slugs)
        return f"""
    <section class="collection" id="{key}" aria-label="{label}">
      <h3>{label}</h3>
      <div class="entries">{entries}
      </div>
      <div class="inspection" hidden></div>
    </section>"""

    jump = "".join(f'<a href="#{key}">{label} <small>{len(slugs)}</small></a>'
                   for key, label, slugs in PLATFORMS)
    collections = "".join(platform(*args) for args in PLATFORMS)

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
    <p class="hello"><b aria-hidden="true"></b>Sweco · Munich, Germany</p>
    <h1>{NAME}</h1>
    <p class="role">{ROLE}</p>
    <p class="lede">I build Revit and Navisworks plugins, desktop apps and AI tools for engineering teams. My work spans six years in Egypt, the UAE and Germany.</p>
    <div class="links">
      <a class="btn primary" href="#work">Explore tools</a>
      <a class="btn" href="#contact">Contact</a>
    </div>
  </div>
  {WORKFLOW}
</div>
</div></div>

<section id="work"><div class="wrap">
  <div class="index-heading">
    <h2>Tools by platform</h2>
    <span>{len(P)} projects</span>
  </div>
  <nav class="platforms" aria-label="Projects by platform">{jump}</nav>
  <div id="catalogue">{collections}
  </div>
  <script src="assets/catalogue.js" defer></script>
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
    <img class="portrait" src="img/headshot.jpg" alt="Portrait of {NAME}" width="84" height="84" loading="lazy">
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
<script>{JS_THEME}</script>
</body></html>"""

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
    W, H = 1200, 630
    base, ink, soft, accent = "#F7F7F5", "#242928", "#505755", "#385D70"
    im = Image.new("RGB", (W, H), base)
    d = ImageDraw.Draw(im)
    shot = p.get('thumb') or next((src for kind, src, *_ in p['media'] if kind in ('img', 'imgn')), None)
    tw = 470 if shot else 1000

    def wrap(text, font, width, lines):
        out, cur = [], ""
        for w in text.split():
            t = (cur + " " + w).strip()
            if d.textlength(t, font=font) <= width or not cur: cur = t  # a word wider than the column gets its own line, not an empty line before it
            else: out.append(cur); cur = w
        out.append(cur)
        if len(out) > lines:
            out = out[:lines]; out[-1] = out[-1].rstrip(".,:;") + "..."
        return out

    x, y = 64, 64
    d.text((x, y), "MOHAMED K. MAHDY", font=mono(19), fill=accent); y += 52
    title = html.unescape(p['title'])
    for size in (64, 56, 48, 42, 36):
        tl = wrap(title, bold(size), tw, 3)
        # smaller type when the title needs three lines or one word (e.g. Revit-Transmitter) is wider than the column
        if (len(tl) <= 2 and max(d.textlength(l, font=bold(size)) for l in tl) <= tw) or size == 36: break
    for line in tl:
        d.text((x, y), line, font=bold(size), fill=ink); y += int(size * 1.12)
    y += 10
    d.text((x, y), html.unescape(p['tag']).upper(), font=mono(19), fill=accent); y += 48
    for line in wrap(html.unescape(p['card']), sans(26), tw, 6 if shot else 4):
        d.text((x, y), line, font=sans(26), fill=soft); y += 37
    d.text((x, H - 64), DOMAIN, font=mono(18), fill=accent)

    if shot:
        bx, by, bw, bh = 576, 56, 568, 518
        with Image.open(os.path.join(SITE, shot)) as original:
            rgba = original.convert("RGBA")
            src = Image.new("RGB", rgba.size, "white")
            src.paste(rgba, mask=rgba.getchannel("A"))
        # Keep the entire interface visible even on narrow or very wide screenshots.
        src.thumbnail((bw, bh), Image.LANCZOS)
        bx += (bw - src.width) // 2
        by += (bh - src.height) // 2
        im.paste(src, (bx, by))
        d.rectangle([bx, by, bx + src.width - 1, by + src.height - 1], outline="#DDDFDB")
    os.makedirs(os.path.join(SITE, 'og'), exist_ok=True)
    im.save(os.path.join(SITE, 'og', p['slug'] + '.png'), optimize=True)
    return True

# ---------------------------------------------------------------- project page
def project_figure(slug):
    names = {'acc-integrations': 'acc-backup', 'clash-management': 'clash-organizer', 'speckle-llm': 'askbim', 'bim-analytics': 'project-health', 'clash-matrix': 'clash-matrix', 'interior-finishes': 'interior-finishes', 'boq-builder': 'boq-builder'}
    if slug not in names:
        return ""
    with open(os.path.join(SITE, "assets", "figures", names[slug] + ".svg"), encoding="utf-8") as file:
        return file.read().strip()


def build_project(i, p):
    gal = ""
    galleries = [('screenshots', p['title'] if p.get('extra_galleries') else 'Screenshots and demos', p['media'])] if p['media'] else []
    editions = p.get('extra_galleries', [])
    for anchor, title, media in galleries + editions:
        items = ""
        for kind, src, cap, *rest in media:
            note = rest[0] if rest else ""
            if kind == 'video':
                el, cls = f'<video src="../{src}" controls muted playsinline preload="metadata"></video>', ''
            else:
                url = image_url(src)
                size = ""
                # Reserve space above linked galleries before lazy PNGs load.
                if src.endswith('.png'):
                    with open(os.path.join(SITE, src), 'rb') as image:
                        image.seek(16)
                        width, height = struct.unpack('>II', image.read(8))
                    size = f' width="{width}" height="{height}" style="height:auto"'
                el = f'<a href="../{url}" target="_blank" rel="noopener"><img src="../{url}" alt="{html.escape(cap)}"{size} loading="lazy"></a>'
                cls = ' class="narrow"' if kind == 'imgn' else ''
            items += f'<figure{cls}>{el}<figcaption><b>{cap}</b>{f"<span>{note}</span>" if note else ""}</figcaption></figure>'
        layout = "gallery"
        panels = sum(kind == "imgn" for kind, *_ in media)
        if panels >= 2 and panels >= len(media) - 1:
            layout += " panel-gallery"
        elif len(media) >= 4 or p["slug"] == "draftpraxis":
            layout += " paired-gallery"
        section_id = f' id="{anchor}"' if anchor else ''
        gal += f"""<section{section_id}><div class="wrap">
  <div class="sec-head"><p class="eyebrow">Gallery</p><h2>{html.escape(title)}</h2></div>
  <div class="{layout}">{items}</div>
</div></section>"""

    body = "".join(f"<p>{b}</p>" for b in p['body'])
    if editions:
        links = "".join(f'<a href="#{anchor}">{html.escape(title)}&nbsp;↓</a>' for anchor, title, _ in galleries + editions)
        body += (f'<nav class="more" aria-label="Screenshot galleries"><p class="eyebrow">Screenshot galleries</p>'
                 f'<div class="links" style="column-gap:24px">{links}</div></nav>')
    text = " ".join([p['title'], p['card'], p['result']] + p['body'] + p.get('features', []))
    text = re.sub(r"<[^>]+>", " ", text)
    # Everyday words (add-in, family, sheet...) match in any case; acronyms and names only as written.
    terms = [(t, d) for t, rx, d in GLOSSARY if re.search(rx, text, 0 if t.isupper() or " " in t or t in ("Revit", "Navisworks", "Speckle") else re.I)]
    gloss = ('<h2>Glossary</h2><dl class="gloss">' + "".join(f"<div><dt>{t}</dt><dd>{d}</dd></div>" for t, d in terms) + '</dl>') if terms else ""
    feats = ('<h2>Features</h2><ul class="features">' + "".join(f"<li>{html.escape(f, quote=False)}</li>" for f in p['features']) + '</ul>') if p.get('features') else ""
    res = f'<div class="result"><span>Result</span>{p["result"]}</div>' if p['result'] else ""
    pnote = f'<p class="pnote">{p["note"]}</p>' if p.get('note') else ""
    details = '\n  '.join(section for section in (body, res, feats, gloss, pnote) if section)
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
{project_figure(p['slug'])}
    <span class="tag">{p['tag']}</span>
    <h1>{p['title']}</h1>
    <p class="subtitle">{p['head']}</p>
    <ul class="chips" aria-label="Built with">{chips}</ul>
  </div>
</div></div>
<section><div class="wrap read pbody">
  <h2>Overview</h2>
  {details}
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
  <span class="byline"><a href="https://mohamedkmahdy.com/" target="_blank" rel="noopener noreferrer">mohamedkmahdy.com</a><span aria-hidden="true">·</span><a href="https://bimplusai.com/" target="_blank" rel="noopener noreferrer">bimplusai.com</a></span>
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

# Old page names point to the current ones, so earlier links keep working. An empty target is the home page:
# the three former collection pages, whose tools now have pages of their own.
REDIRECTS = {"genq": "boq-builder", "qubecta": "boq-builder", "rifadex": "interior-finishes", "bimnox": "bim-batch", "batch-tools": "bim-batch", "model-health": "bim-batch", "revit-batch": "bim-batch", "rimacos": "clash-matrix",
             "revit-add-ins": "", "revit-automation": "", "curtain-panels": ""}

# ---------------------------------------------------------------- write
os.makedirs(OUT_PROJ, exist_ok=True)
open(os.path.join(SITE, "CNAME"), "w").write(DOMAIN + "\n")
CSS_VER = hashlib.sha1(CSS.encode()).hexdigest()[:8]
open(os.path.join(SITE, 'style.css'), 'w').write(CSS)
open(os.path.join(SITE, 'index.html'), 'w').write(build_index())
og_made = [build_og(p) for p in P]
# preview images of pages that no longer exist (renamed or split projects)
for f in (os.listdir(os.path.join(SITE, 'og')) if os.path.isdir(os.path.join(SITE, 'og')) else []):
    if f.endswith('.png') and not f.startswith('note-') and f[:-4] not in ORDER:
        os.remove(os.path.join(SITE, 'og', f))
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
    href, canon, label = (f"{new}.html", f"{BASE}/projects/{new}", f"{new}.html") if new else ("../index.html", BASE + "/", "the home page")
    open(os.path.join(OUT_PROJ, old + '.html'), 'w').write(
        f'<!doctype html><meta charset="utf-8"><title>Moved</title>'
        f'<meta http-equiv="refresh" content="0; url={href}"><link rel="canonical" href="{canon}">'
        f'<p>This page moved to <a href="{href}">{label}</a>.</p>')
# Cloudflare Pages answers these with a real 301 before the HTML stubs above are ever served.
def moved_to(new): return f"/projects/{new}" if new else "/"
open(os.path.join(SITE, '_redirects'), 'w').write("".join(
    f"/projects/{old} {moved_to(new)} 301\n/projects/{old}.html {moved_to(new)} 301\n" for old, new in REDIRECTS.items())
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
    n = len(p['media']) + sum(len(media) for _, _, media in p.get('extra_galleries', []))
    print(f"  projects/{p['slug']}.html  ({n} media)" if n else f"  projects/{p['slug']}.html")

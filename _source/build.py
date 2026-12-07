"""Builds the portfolio site into ./docs (served by GitHub Pages).

Run:  python3 build.py

To add a project: copy a file in content/projects/, edit it, run the build.
Visitor counter: set GOATCOUNTER_CODE below to your GoatCounter site code.
"""
import json, glob, os, shutil, html

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "docs")
SITE_URL = "https://manasa-veena-nalla.github.io"
GOATCOUNTER_CODE = "manasaveena"  # e.g. "manasa" -> https://manasa.goatcounter.com

NAME = "Manasa Veena Nalla"
TITLE = "Data & Business Analyst | Supply Chain & ERP"
EMAIL = "manasaveenanalla25@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/manasaveenanalla"
TAGLINE = "I help teams make better business decisions by turning their data into clear, practical insights."
CATEGORIES = ["Dashboards & BI", "Financial Analysis", "Process & Supply Chain", "AI & Automation", "Data Governance & Research"]

e = html.escape

ICONS = {
 "chart": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 3v18h18"/><path d="M7 15l4-4 3 3 5-6"/></svg>',
 "box": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 8l-9-5-9 5 9 5 9-5z"/><path d="M3 8v8l9 5 9-5V8"/><path d="M12 13v8"/></svg>',
 "erp": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="4" width="18" height="6" rx="2"/><rect x="3" y="14" width="18" height="6" rx="2"/><path d="M7 7h.01M7 17h.01"/></svg>',
 "mic": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="9" y="2" width="6" height="12" rx="3"/><path d="M5 11a7 7 0 0014 0M12 18v4"/></svg>',
 "q": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 8v4l3 2"/></svg>',
 "check": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6L9 17l-5-5"/></svg>',
 "users": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="9" cy="8" r="4"/><path d="M2 21a7 7 0 0114 0M17 11a3 3 0 100-6M22 21a6 6 0 00-4-5.7"/></svg>',
 "mail": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/></svg>',
 "in": '<svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M4.98 3.5a2.5 2.5 0 110 5 2.5 2.5 0 010-5zM3 9h4v12H3zM9 9h3.8v1.7h.05c.53-1 1.83-2.05 3.77-2.05 4.03 0 4.78 2.65 4.78 6.1V21h-4v-5.5c0-1.3-.02-3-1.83-3-1.83 0-2.12 1.43-2.12 2.9V21H9z"/></svg>',
}

def load_projects():
    ps = [json.load(open(f, encoding="utf-8")) for f in sorted(glob.glob(os.path.join(ROOT, "content/projects/*.json")))]
    return sorted(ps, key=lambda p: p["order"])

def page(title, desc, body, active, depth=0, path=""):
    pre = "../" * depth
    nav = [("Home", "index.html"), ("About", "about.html"), ("Experience", "experience.html"),
           ("Projects", "projects.html"), ("Leadership", "leadership.html"), ("Contact", "contact.html")]
    links = "".join(f'<li><a class="link{" active" if n == active else ""}" href="{pre}{h}">{n}</a></li>' for n, h in nav)
    gc = (f'<script data-goatcounter="https://{GOATCOUNTER_CODE}.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>'
          if GOATCOUNTER_CODE else "")
    full_title = title if title.startswith(NAME) else f"{title} | {NAME}"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full_title)}</title>
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(full_title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE_URL}/{path}">
<meta property="og:image" content="{SITE_URL}/assets/img/og-image.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="627">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{pre}assets/img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{pre}assets/css/style.css">
</head>
<body>
<header class="site-header">
  <nav class="wrap nav" aria-label="Main">
    <a class="brand" href="{pre}index.html"><span class="mark">MN</span>{NAME}</a>
    <button class="menu-btn" aria-label="Open menu" aria-expanded="false">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 6h16M4 12h16M4 18h16"/></svg>
    </button>
    <ul>{links}</ul>
  </nav>
</header>
<main>
{body}
</main>
<footer class="site-footer">
  <div class="wrap">
    <span>&copy; 2026 {NAME}</span>
    <span class="links"><a href="mailto:{EMAIL}">Email</a><a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a></span>
  </div>
</footer>
<script src="{pre}assets/js/main.js"></script>
{gc}
</body>
</html>
"""

def project_card(p, pre=""):
    thumb = f'{pre}assets/img/{p["thumb"]}'
    return f"""<a class="card reveal" href="{pre}projects/{p['slug']}.html" data-category="{e(p['category'])}">
  <div class="thumb"><img src="{thumb}" alt="{e(p['short'])} preview" loading="lazy"></div>
  <div class="body"><span class="tag">{e(p['category'])}</span><h3>{e(p['short'])}</h3><p>{e(p['card'])}</p><span class="more">View project &rarr;</span></div>
</a>"""

SKILLS = [
 ("Data & Analytics", ["Power BI", "SQL", "Excel (XLOOKUP, Pivot Tables, charts)", "Power Query", "DAX", "Data visualization", "KPI reporting", "Statistical analysis"]),
 ("Business Analysis", ["Requirements gathering", "BRD/FRD", "User stories", "UAT", "Gap analysis", "Root cause analysis", "Process mapping", "Stakeholder management"]),
 ("Supply Chain & ERP", ["Procurement", "Inventory management", "Inventory control", "Demand planning", "Vendor coordination", "Order fulfillment", "SAP S/4HANA (MM, SD)", "SAP BW/4HANA"]),
 ("Tools", ["JIRA", "Azure DevOps", "Figma", "MS Visio", "SharePoint", "Agile/Scrum", "Claude"]),
]

def skills_html():
    return "".join(f'<div class="skill-group reveal"><h4>{e(g)}</h4><div class="chips">' +
                   "".join(f'<span class="chip">{e(s)}</span>' for s in items) + "</div></div>" for g, items in SKILLS)

def cta():
    return f"""<section class="section"><div class="wrap"><div class="cta reveal">
  <h2>Let's Explore What's Possible</h2>
  <p>I'm looking for roles where data meets the business: <strong>Data &amp; BI Analyst</strong>, <strong>Supply Chain &amp; Operations Analyst</strong> and <strong>Business Analyst</strong>. If that's what you're hiring for, I'd love to talk.</p>
  <div class="btn-row"><a class="btn primary" href="mailto:{EMAIL}">Email me</a><a class="btn ghost" href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a></div>
</div></div></section>"""

def build_home(ps):
    feat = "".join(project_card(p) for p in ps if p["featured"])
    how = [("q", "Start with the business question.", "Running inventory taught me to begin with the decision someone has to make, not the dataset."),
           ("check", "Clean data, honest numbers.", "I check the data before I chart it, and I say what it can't tell us."),
           ("users", "Built for the people who use it.", "Dashboards shaped around the audience who uses them and the decisions they need to make.")]
    how_html = "".join(f'<div class="info-card reveal"><div class="icon">{ICONS[i]}</div><h3>{e(t)}</h3><p>{e(d)}</p></div>' for i, t, d in how)
    body = f"""<section class="hero"><div class="wrap hero-grid">
  <div class="hero-photo reveal"><img src="assets/img/headshot.jpg" alt="Portrait of {NAME}"></div>
  <div class="reveal">
    <div class="hello">Hello, I'm</div>
    <h1>{NAME}</h1>
    <div class="title">{TITLE}</div>
    <p class="lead">{TAGLINE} I've managed procurement and inventory for a wholesale distributor and worked as a Business Analyst on an ERP rolled out across 140+ city governments. I bring that operations experience to every dashboard and analysis I build.</p>
    <div class="btn-row"><a class="btn primary" href="projects.html">View my projects</a><a class="btn ghost" href="contact.html">Contact me</a></div>
  </div>
</div></section>
<section class="section soft"><div class="wrap">
  <div class="eyebrow">Featured work</div><h2>Selected projects</h2>
  <p class="lead muted" style="margin-bottom:32px">Analysis and dashboards built around real business questions.</p>
  <div class="grid cols-3">{feat}</div>
  <div style="margin-top:32px"><a class="btn ghost" href="projects.html">See all projects &rarr;</a></div>
</div></section>
<section class="section"><div class="wrap">
  <div class="eyebrow">How I work</div><h2>Business first, then the data</h2>
  <div class="grid cols-3" style="margin-top:28px">{how_html}</div>
</div></section>
<section class="section soft"><div class="wrap">
  <div class="eyebrow">Skills</div><h2>What I work with</h2>
  <div class="grid cols-4" style="margin-top:28px">{skills_html()}</div>
</div></section>
{cta()}"""
    return page(f"{NAME} | {TITLE}", TAGLINE, body, "Home", path="")

def build_about():
    bring = [("chart", "Analytics", "Power BI dashboards, SQL, Excel, Power Query and DAX, KPI reporting"),
             ("box", "Operations know-how", "Procurement, inventory, vendor management and order fulfillment, from doing the work myself"),
             ("erp", "ERP and systems", "SAP S/4HANA (MM, SD), SAP BW/4HANA, requirements and UAT for an ERP rollout"),
             ("mic", "Communication and public speaking", "9+ years of public speaking since 2017, from student workshops and personality development sessions to panels, conferences and full events I've hosted. I adapt how I communicate to the room, from a room of students to an audience of executives and senior officials.")]
    bring_html = "".join(f'<div class="info-card reveal"><div class="icon">{ICONS[i]}</div><h3>{e(t)}</h3><p>{e(d)}</p></div>' for i, t, d in bring)
    body = f"""<section class="page-head"><div class="wrap">
  <div class="eyebrow">About</div><h1>From the warehouse floor to the dashboard</h1>
</div></section>
<section style="padding-bottom:72px"><div class="wrap about-grid">
  <div class="reveal">
    <p class="pull">I work where business and data meet: understanding how a team really operates, then using data to help it decide better.</p>
    <p class="indent">I started out working for a wholesale apparel distributor. I managed inventory and procurement for 38+ brands, coordinated with 17+ vendors, and handled orders, receivables and payables. Most of it ran on ledgers and manual records, which taught me how much better decisions get when the right numbers are in front of you.</p>
    <p class="indent">At VMax e-Solutions, I worked as a Business Analyst on a Waste Management ERP rolled out to 140+ urban local bodies. I gathered requirements, led UAT, and presented project updates to executives and clients. That work led me to an MS in Business Analytics at Webster University in St. Louis. Today I build the dashboards and analysis I used to wish I had.</p>
    <h2 style="font-size:1.4rem;margin-top:36px">Education</h2>
    <div class="edu"><div class="edu-item"><span class="icon"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 10L12 5 2 10l10 5 10-5z"/><path d="M6 12v5c3 2 9 2 12 0v-5"/></svg></span><div class="edu-main"><b>MS, Business Analytics</b><span>Webster University, St. Louis, MO</span><small>Jan 2025 &ndash; May 2026</small></div><span class="gpa">GPA 3.67</span></div><div class="edu-item"><span class="icon"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 10L12 5 2 10l10 5 10-5z"/><path d="M6 12v5c3 2 9 2 12 0v-5"/></svg></span><div class="edu-main"><b>Bachelor of Business Administration</b><span>Government City College (Osmania University), Hyderabad, India</span><small>Aug 2020 &ndash; May 2023</small></div><span class="gpa">GPA 3.56</span></div></div>
    <div class="award"><span class="icon"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="9" r="6"/><path d="M8.5 14L7 22l5-3 5 3-1.5-8"/></svg></span><div><small>Recognition</small><b>SAP Student Recognition Award</b><span>SAP University Alliances</span></div></div>
  </div>
  <div class="about-photo reveal"><img src="assets/img/about.jpg" alt="{NAME} on the Webster University campus" loading="lazy"></div>
</div></section>
<section class="section soft"><div class="wrap">
  <div class="eyebrow">What I bring</div><h2>Four things I bring to a team</h2>
  <div class="grid cols-2" style="margin-top:28px">{bring_html}</div>
  <div class="link-band reveal"><div><b>Outside work, I lead, facilitate and speak.</b><span>Student clubs, youth programs, panels and 9+ years of public speaking.</span></div><a class="btn primary" href="leadership.html">See my leadership work &rarr;</a></div>
</div></section>"""
    return page("About", "From operations and ERP work to business and data analysis.", body, "About", path="about.html")

EXPERIENCE = [
 ("Business Analyst", "VMax e-Solutions India Pvt. Ltd.", "Hyderabad, India", "Aug 2023 &ndash; Aug 2024", [
   "Delivered business and functional requirements and wireframes for a Waste Management ERP rolled out to 140+ urban local bodies, and for a Faecal Sludge &amp; Septage Management (FSSM) services platform, by translating stakeholder needs into clear specifications.",
   "Cut rework by 30% by standardizing 10+ BRDs/FRDs, user stories and acceptance criteria, and running end-user workshops.",
   "Reduced post-UAT change requests by leading UAT, writing test cases, and logging defects with clear reproduction steps ahead of go-live.",
   "Wrote user manuals and trained end users on the FSSM platform.",
   "Contributed to a 25% improvement in ERP delivery efficiency as part of the project team.",
   "Kept C-suite executives and clients aligned by tracking milestones and delivering 15+ presentations, proposals and product demos.",
   "Delivered a statewide FSSM conference for 180+ attendees, including IAS officers and municipal commissioners from 140 urban local bodies, by moderating the event and managing its end-to-end logistics.",
   "Showcased WasteWyzERP to national and international delegates at Smart Cities India Expo, New Delhi (Jan 2024), by representing VMax at the product booth."]),
 ("Supply Chain &amp; Operations Coordinator", "Sri Laxmi Narsimha Wholesale Distributors", "Nizamabad, India", "Oct 2019 &ndash; Jul 2023", [
   "Reduced stockouts on best-selling lines by setting reorder quantities from past sales and seasonal demand.",
   "Managed procurement and inventory for 38+ apparel brands by organizing stock by brand, size, category and season.",
   "Maintained steady supply from 17+ vendors and suppliers by negotiating orders, pricing and payment terms.",
   "Served 68+ wholesale clients with a 75% customer retention rate.",
   "Kept orders and cash flow on track by managing order processing, accounts receivable and payable, and warehouse stock movement."]),
 ("Human Resources Trainee", "Marigold Hotels by Greenpark", "Hyderabad, India", "Dec 2019 &ndash; Mar 2020", [
   "Built a working understanding of people processes and guest operations by training in HR, with exposure to front office and learning and development."]),
 ("Personality Development Assistant", "Corevision Edupreneurs Pvt. Ltd.", "India", "Dec 2017 &ndash; Sep 2019", [
   "Engaged audiences averaging 80+ students per session by leading personality development sessions.",
   "Guided students in choosing educational programs that fit their academic and career goals, presenting options and supporting their decisions."]),
]

def build_experience():
    items = "".join(f"""<div class="t-item reveal"><div class="t-meta">{d} &middot; {loc}</div><h3>{t}</h3><div class="t-org">{org}</div>
<ul>{''.join(f'<li>{b}</li>' for b in bullets)}</ul></div>""" for t, org, loc, d, bullets in EXPERIENCE)
    body = f"""<section class="page-head"><div class="wrap">
  <div class="eyebrow">Experience</div><h1>Operations, ERP and analysis, learned by doing the work</h1>
</div></section>
<section style="padding-bottom:72px"><div class="wrap" style="max-width:860px">
  <div class="timeline">{items}</div>
  <p class="note">Work for VMax e-Solutions and its government clients is described at a high level only. No client documents, screenshots or data appear on this site.</p>
</div></section>"""
    return page("Experience", "Business Analyst at VMax e-Solutions and supply chain and operations work for a wholesale distributor.", body, "Experience", path="experience.html")

def build_projects(ps):
    filt = '<button class="filter active" data-filter="all" aria-pressed="true">All</button>' + "".join(
        f'<button class="filter" data-filter="{e(c)}" aria-pressed="false">{e(c)}</button>' for c in CATEGORIES)
    cards = "".join(project_card(p) for p in ps)
    body = f"""<section class="page-head"><div class="wrap">
  <div class="eyebrow">Projects</div><h1>Projects</h1>
  <p class="lead">Dashboards, financial analysis, process improvement and AI workflows. Each one starts with a business question.</p>
</div></section>
<section style="padding-bottom:72px"><div class="wrap">
  <div class="filters" role="group" aria-label="Filter projects by category">{filt}</div>
  <div class="grid cols-3 project-grid">{cards}</div>
</div></section>"""
    return page("Projects", "Power BI dashboards, financial analysis, process improvement and AI workflow projects.", body, "Projects", path="projects.html")

def artifact_html(key):
    if key == "pfizer_chart":
        sales = [41.65, 81.29, 101.18, 59.55, 63.63]; ni = [9.20, 22.03, 31.41, 2.16, 8.06]
        xs = [80 + i * 130 for i in range(5)]; y = lambda v: 300 - v * 2.5
        grid = "".join(f'<line x1="60" x2="660" y1="{y(v)}" y2="{y(v)}" stroke="#EEF0F3"/><text x="50" y="{y(v)+4}" font-size="12" fill="#6B7280" text-anchor="end">${v}B</text>' for v in (0, 25, 50, 75, 100))
        def line(vals, c, dash=""):
            pts = " ".join(f"{x},{y(v):.1f}" for x, v in zip(xs, vals))
            dots = "".join(f'<circle cx="{x}" cy="{y(v):.1f}" r="5" fill="#fff" stroke="{c}" stroke-width="3"/><text x="{x}" y="{y(v)-12:.1f}" font-size="12" font-weight="600" fill="#111827" text-anchor="middle">{v:g}</text>' for x, v in zip(xs, vals))
            return f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="3.5" stroke-linejoin="round" {dash}/>{dots}'
        years = "".join(f'<text x="{x}" y="325" font-size="13" fill="#6B7280" text-anchor="middle">{yr}</text>' for x, yr in zip(xs, range(2020, 2025)))
        return f"""<figure><div class="chart-box"><div class="legend"><span style="--c:#5B2A86">Sales ($B)</span><span style="--c:#B794D6">Net income ($B)</span></div>
<svg viewBox="0 0 680 340" role="img" aria-label="Pfizer sales and net income 2020 to 2024"><title>Pfizer sales and net income, 2020 to 2024</title>{grid}{line(sales,'#5B2A86')}{line(ni,'#B794D6')}{years}</svg></div>
<figcaption>Pfizer sales and net income, FY2020&ndash;2024 ($ billions). Sales peaked in 2022, fell 41% in 2023 and recovered slightly in 2024.</figcaption></figure>"""
    if key == "pfizer_table":
        rows = [("Current ratio", "0.91", "1.17", "3.42", "3.67"), ("Quick ratio", "0.69", "0.92", "3.36", "3.62"),
                ("Total asset turnover", "0.26", "0.30", "0.37", "0.23"), ("Average collection period (days)", "69.7", "65.8", "47.5", "40.4"),
                ("Debt to assets", "0.61", "0.59", "0.25", "0.23"), ("Net profit margin", "3.6%", "12.6%", "&minus;68.8%", "&minus;112.8%"),
                ("Return on assets", "1.0%", "3.7%", "&minus;25.6%", "&minus;22.8%"), ("Equity multiplier", "2.54", "2.41", "1.33", "1.30"), ("P/E ratio", "76.6", "18.8", "n/a (loss)", "n/a (loss)")]
        tr = "".join(f"<tr><td>{r[0]}</td><td>{r[1]}</td><td><b>{r[2]}</b></td><td>{r[3]}</td><td>{r[4]}</td></tr>" for r in rows)
        return f"""<figure><div class="table-wrap"><table class="clean"><tr><th>Ratio</th><th>Pfizer FY23</th><th>Pfizer FY24</th><th>Moderna FY23</th><th>Moderna FY24</th></tr>{tr}</table></div>
<figcaption>Key ratios, Pfizer vs Moderna, calculated from public financial statements.</figcaption></figure>"""
    if key == "o2c_flow":
        before = ["Order taken by phone, email or in person and typed into spreadsheets", "Warehouse checks stock by hand", "Payments recorded in spreadsheets by finance", "Devices prepared and packed", "Shipping arranged manually with logistics partners", "Invoices created by hand for each order", "Payments reconciled manually"]
        after = ["Orders entered once in the ERP, with no re-typing", "Real-time inventory visible to sales and warehouse", "Payments linked to orders and invoices automatically", "Picking and packing driven by the order record", "Shipping and tracking integrated with logistics", "Invoices generated from the order", "Reconciliation and reporting on a live dashboard"]
        return f"""<figure><div class="flow"><div class="col"><h4>Today: manual, 7 steps</h4><ol>{''.join(f'<li>{s}</li>' for s in before)}</ol></div>
<div class="col after"><h4>With an integrated ERP</h4><ol>{''.join(f'<li>{s}</li>' for s in after)}</ol></div></div>
<figcaption>The as-is order-to-cash process compared with the ERP-enabled process.</figcaption></figure>"""
    if key == "o2c_table":
        rows = [("Manual data entry errors", "Automated order processing"), ("No real-time inventory view", "Real-time inventory management"),
                ("Delays between departments", "Integrated warehouse and logistics"), ("Invoicing and payments not linked to finance", "Automated financial integration"),
                ("No end-to-end order tracking", "Central reporting and dashboards")]
        tr = "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in rows)
        return f'<figure><div class="table-wrap"><table class="clean"><tr><th>Gap</th><th>ERP fix</th></tr>{tr}</table></div><figcaption>Each gap matched to the ERP capability that closes it.</figcaption></figure>'
    if key == "supplier_table":
        rows = [("Cost", "25%", 4, "1.00", 5, "1.25"), ("Quality", "25%", 5, "1.25", 4, "1.00"), ("Reliability", "20%", 4, "0.80", 3, "0.60"),
                ("Lead time", "10%", 3, "0.30", 4, "0.40"), ("Compliance", "10%", 5, "0.50", 4, "0.40"), ("Sustainability", "10%", 4, "0.40", 3, "0.30")]
        tr = "".join(f"<tr><td>{r[0]}</td><td>{r[1]}</td><td>{r[2]}</td><td>{r[3]}</td><td>{r[4]}</td><td>{r[5]}</td></tr>" for r in rows)
        tr += "<tr><td><b>Total</b></td><td>100%</td><td></td><td><b>4.25</b></td><td></td><td><b>3.95</b></td></tr>"
        return f'<figure><div class="table-wrap"><table class="clean"><tr><th>Criterion</th><th>Weight</th><th>A rating</th><th>A weighted</th><th>B rating</th><th>B weighted</th></tr>{tr}</table></div><figcaption>Weighted evaluation matrix (ratings 1&ndash;5, hypothetical).</figcaption></figure>'
    if key == "supplier_chart":
        crit = [("Cost", 1.00, 1.25), ("Quality", 1.25, 1.00), ("Reliability", .80, .60), ("Lead time", .30, .40), ("Compliance", .50, .40), ("Sustainability", .40, .30)]
        g = ""
        for i, (c, a, b) in enumerate(crit):
            yy = 20 + i * 52
            g += f'<text x="120" y="{yy+20}" font-size="13" fill="#374151" text-anchor="end">{c}</text>'
            g += f'<rect x="132" y="{yy+4}" width="{a*360:.0f}" height="16" rx="4" fill="#5B2A86"/><text x="{138+a*360:.0f}" y="{yy+17}" font-size="11" fill="#111827">{a:.2f}</text>'
            g += f'<rect x="132" y="{yy+24}" width="{b*360:.0f}" height="16" rx="4" fill="#B794D6"/><text x="{138+b*360:.0f}" y="{yy+37}" font-size="11" fill="#111827">{b:.2f}</text>'
        return f"""<figure><div class="chart-box"><div class="legend"><span style="--c:#5B2A86">Supplier A</span><span style="--c:#B794D6">Supplier B</span></div>
<svg viewBox="0 0 640 335" role="img" aria-label="Weighted score by criterion for Supplier A and Supplier B"><title>Weighted score by criterion</title>{g}</svg></div>
<figcaption>Weighted score by criterion. B leads on cost and lead time; A leads everywhere else.</figcaption></figure>"""
    if key == "ai_flow":
        steps = [("1", "Build the database", "Claude researches 820+ hiring companies: industry, roles, careers site, sponsorship history", "both"), ("2", "Daily pick", "I choose a few companies to focus on", True),
                 ("3", "Find and score", "Prompt 1: Claude finds recent openings and rates fit", False), ("4", "Analyze the JD", "Prompt 2: apply or skip, and same or tailored resume", False),
                 ("5", "Decide and apply", "I make the final call", True)]
        s = "".join(f'<div class="step"><span class="num">{n}</span><div class="st"><b>{t}</b>{d}</div><span class="who{" me" if h else ""}">{"Me + Claude" if h=="both" else ("Me" if h else "Claude")}</span></div>' for n, t, d, h in steps)
        return f'<figure><div class="steps">{s}</div><figcaption>The workflow from database to decision, and who does each step.</figcaption></figure>'
    if key == "privacy_principles":
        items = [("Informed consent", "Employees know what is collected and why, and agree to it"), ("Data minimization", "Collect only what the job truly needs"),
                 ("Access and opt-out", "Employees can see their data and opt out of non-essential tracking"), ("Accountability", "Every access is logged and reviewed"),
                 ("Privacy by design", "Protections are built into systems from the start")]
        st = "".join(f'<div class="step"><span class="num">{i}</span><div class="st"><b>{t}</b>{d}</div></div>' for i, (t, d) in enumerate(items, 1))
        return f'<figure><div class="steps">{st}</div><figcaption>The five governance principles the literature points to.</figcaption></figure>'
    return ""

def build_project_pages(ps):
    out = {}
    for i, p in enumerate(ps):
        arts = ""
        for a in p["artifacts"]:
            if "img" in a:
                arts += f'<figure><a href="../assets/img/{a["img"]}" target="_blank" rel="noopener"><img src="../assets/img/{a["img"]}" alt="{e(a["caption"])}" loading="lazy"></a><figcaption>{e(a["caption"])} (click to enlarge)</figcaption></figure>'
            else:
                arts += artifact_html(a["html"])
        pdf = f'<p><a class="btn ghost" href="../assets/pdf/{p["pdf"]}" target="_blank" rel="noopener">View the dashboard as a PDF</a></p>' if p.get("pdf") else ""
        if p.get("links"):
            pdf += '<div class="btn-row" style="margin-top:0">' + "".join(f'<a class="btn ghost" href="../assets/pdf/{f}" target="_blank" rel="noopener">{e(t)}</a>' for t, f in p["links"]) + '</div>'
        findings = "".join(f"<li>{e(f)}</li>" for f in p["findings"])
        tools = "".join(f'<span class="chip">{e(t)}</span>' for t in p["tools"])
        prev_p = ps[i - 1] if i > 0 else None
        next_p = ps[i + 1] if i < len(ps) - 1 else None
        nav = (f'<a href="{prev_p["slug"]}.html">&larr; {e(prev_p["short"])}</a>' if prev_p else "<span></span>") + \
              (f'<a href="{next_p["slug"]}.html">{e(next_p["short"])} &rarr;</a>' if next_p else "<span></span>")
        def sec(t, c): return f'<div class="p-section reveal"><h2>{t}</h2><p>{e(c)}</p></div>'
        body = f"""<section class="p-head"><div class="wrap">
  <a class="back" href="../projects.html">&larr; All projects</a>
  <span class="tag" style="display:block;width:max-content">{e(p['category'])}</span>
  <h1 style="font-size:clamp(1.9rem,4vw,2.8rem)">{e(p['title'])}</h1>
  <p class="lead">{e(p['card'])}</p>
</div></section>
<section style="padding-bottom:72px"><div class="wrap p-grid">
  <article>
    {sec('Problem', p['problem'])}
    {sec('Objective', p['objective'])}
    {sec('Data', p['data'])}
    {sec('Approach', p['approach'])}
    <div class="p-section reveal"><h2>Key findings</h2><ul class="findings">{findings}</ul></div>
    {sec('Recommendation', p['recommendation'])}
    <div class="p-section reveal"><h2>Artifacts</h2>{arts}{pdf}</div>
    <p class="disclaimer">{e(p['disclaimer'])}</p>
    <div class="p-nav">{nav}</div>
  </article>
  <aside class="p-aside">
    <div class="block"><h4>Category</h4>{e(p['category'])}</div>
    <div class="block"><h4>Tools</h4><div class="chips">{tools}</div></div>
    <div class="block"><h4>Type</h4>{p.get('type') or ('Personal project' if p['category']=='AI & Automation' else 'Academic project')}</div>
  </aside>
</div></section>"""
        out[p["slug"]] = page(p["short"], p["card"], body, "Projects", depth=1, path=f"projects/{p['slug']}.html")
    return out

LEADERSHIP = [
 ("Jul 2025 &ndash; Jan 2026", "Marketing &amp; PR Chair", "The Business Club, Webster University", [
  "Drew 80+ students into club programs",
  "Planned and created promotional content for club events",
  "Hosted the club's events, including networking events for 38+ participants",
  "Moderated the BizConnect panel &ldquo;The New Bottom Line: People, Planet &amp; Purpose&rdquo;"]),
 ("Jul 2023 &ndash; Feb 2024", "Youth Facilitator", "Rubaroo", [
  "Led gender awareness, safety, leadership and confidence sessions for 55+ adolescent girls",
  "Created space for open discussion and participation",
  "Ran awareness campaigns in colleges"]),
 ("Jan 2022 &ndash; May 2023", "Lead Student Coordinator", "Lexis English Club, Government City College, Hyderabad", [
  "Helped build the club from scratch with the English Department",
  "Organized multiple events to help students improve their English language and literature skills",
  "Represented the English Department at a national-level intercollegiate competition, leading a month-long project with a team of four"]),
 ("Aug 2021 &ndash; Jan 2022", "Lead Student Coordinator", "Women Empowerment Cell, Government City College, Hyderabad", [
  "Organized workshops on confidence, practical skills and financial independence for women students",
  "Reached students from remote and minority backgrounds"]),
]

GALLERY = [
 ("g-fssm.jpg|center 45%", "FSSM state-wide conference, Hyderabad", "Moderating and managing a state-wide conference for 180+ government officials from 140 urban local bodies"),
 ("g-bizconnect.jpg", "BizConnect panel, Webster University", "Moderating &ldquo;The New Bottom Line: People, Planet &amp; Purpose&rdquo;"),
 ("g-expo.jpg|center 35%", "Smart Cities India Expo, New Delhi", "With the VMax team at our WasteWyzERP booth, showcasing the product to national and international delegates"),
 ("g-rubaroo.jpg|center 40%", "Rubaroo with Gender event", "Giving a speech on gender discrimination, along with an original poem I wrote, at an event that uses talks and art to build gender awareness"),
 ("g-talks-ties.jpg|center 30%", "Talks &amp; Ties: Biz Tech Bash, Webster University", "Hosting the full event for the Business Club"),
 ("g-personality.jpg", "Personality development sessions, Corevision", "Leading a session for students, averaging 80+ per session"),
 ("g-qa.jpg", "Literature review presentation, Webster University", "Presenting our group&rsquo;s literature review on data privacy for employees in private corporations, and leading the Q&amp;A"),
 ("g-workshop.jpg|center 12%", "Public speaking session, VMax e-Solutions", "Leading a session on improving public speaking skills"),
]

def build_leadership():
    cards = "".join(f'<div class="lead-card reveal"><div class="t-meta">{d}</div><h3>{t}</h3><div class="t-org">{o}</div><ul>{"".join(f"<li>{x}</li>" for x in txt)}</ul></div>' for d, t, o, txt in LEADERSHIP)
    gal = "".join(f'<figure class="g-item reveal" style="margin:0"><div class="ph"><img src="assets/img/{img.split("|")[0]}" alt="{t}" loading="lazy" style="object-position:{img.split("|")[1] if "|" in img else "center"}"></div><figcaption class="cap"><b>{t}</b>{c}</figcaption></figure>' for img, t, c in GALLERY)
    body = f"""<section class="page-head"><div class="wrap">
  <div class="eyebrow">Leadership</div><h1>Leading, facilitating and speaking</h1>
  <p class="lead">Roles where I built communities, ran events and helped people grow, from student clubs to youth programs.</p>
</div></section>
<section style="padding-bottom:72px"><div class="wrap">
  <h2 style="font-size:1.5rem;margin-bottom:24px">Leadership and community</h2>
  <div class="grid cols-2">{cards}</div>
</div></section>
<section class="section soft"><div class="wrap">
  <div class="eyebrow">Speaking and facilitation</div><h2>In the room</h2>
  <p class="lead muted" style="margin-bottom:32px">9+ years of public speaking, hosting and facilitation.</p>
  <div class="gallery">{gal}</div>
</div></section>"""
    return page("Leadership", "Leadership, community work, public speaking and facilitation.", body, "Leadership", path="leadership.html")

def build_contact():
    body = f"""<section class="page-head"><div class="wrap">
  <div class="eyebrow">Contact</div><h1>Let's talk</h1>
  <p class="lead">I'm open to roles where data meets the business: <strong>Data &amp; BI Analyst</strong>, <strong>Supply Chain &amp; Operations Analyst</strong> and <strong>Business Analyst</strong>.</p>
</div></section>
<section style="padding-bottom:96px"><div class="wrap contact-box">
  <a class="contact-row" href="mailto:{EMAIL}"><span class="icon">{ICONS['mail']}</span><span><small>Email</small>{EMAIL}</span></a>
  <a class="contact-row" href="{LINKEDIN}" target="_blank" rel="noopener"><span class="icon">{ICONS['in']}</span><span><small>LinkedIn</small>linkedin.com/in/manasaveenanalla</span></a>
</div></section>"""
    return page("Contact", "Get in touch with Manasa Veena Nalla.", body, "Contact", path="contact.html")

def main():
    ps = load_projects()
    if os.path.isdir(OUT):
        for name in os.listdir(OUT):
            pth = os.path.join(OUT, name)
            shutil.rmtree(pth) if os.path.isdir(pth) else os.remove(pth)
    else:
        os.makedirs(OUT)
    shutil.copytree(os.path.join(ROOT, "static"), os.path.join(OUT, "assets"))
    os.makedirs(os.path.join(OUT, "projects"))
    files = {"index.html": build_home(ps), "about.html": build_about(), "experience.html": build_experience(),
             "projects.html": build_projects(ps), "leadership.html": build_leadership(), "contact.html": build_contact()}
    for slug, h in build_project_pages(ps).items():
        files[f"projects/{slug}.html"] = h
    for f, h in files.items():
        open(os.path.join(OUT, f), "w", encoding="utf-8").write(h)
    open(os.path.join(OUT, ".nojekyll"), "w").close()
    urls = "".join(f"<url><loc>{SITE_URL}/{'' if f=='index.html' else f}</loc></url>" for f in files)
    open(os.path.join(OUT, "sitemap.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>')
    print(f"Built {len(files)} pages into {OUT}")

if __name__ == "__main__":
    main()

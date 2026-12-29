#!/usr/bin/env python3
"""Generate the RoomRoster static marketing site."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://deftonez42.github.io/homekeeper-privacy/"
PLAY = "https://play.google.com/store/apps/details?id=com.homekeeper.records"
EMAIL = "homekeepersupport1@gmail.com"

PRIVACY_INNER = """
      <p class="eyebrow">RoomRoster</p>
      <h1>Privacy Policy</h1>

      <div class="callout">
        Your house stays on your device. RoomRoster has no accounts, no cloud servers, no ads, and no analytics.
      </div>

      <p class="updated">Last updated: December 29, 2026</p>

      <h2>What RoomRoster stores</h2>
      <p>
        RoomRoster stores all app data 100% locally on the device. Rooms, items, photos, PDFs, paint notes,
        maintenance reminders, storage bins, and ZIP backups stay in on-device storage that you control.
        Uninstalling the app, clearing site data, or resetting RoomRoster removes that local data.
      </p>

      <h2>What RoomRoster does not collect</h2>
      <ul>
        <li>No RoomRoster account, login, or cloud sync</li>
        <li>No RoomRoster servers that receive your inventory</li>
        <li>No ads, advertising ID, or ad tracking</li>
        <li>No analytics, crash telemetry, or usage profiles sent to RoomRoster</li>
        <li>No location, contacts, microphone, or background tracking</li>
      </ul>

      <h2>Deleting your data</h2>
      <p>
        RoomRoster has no accounts and does not send your records to any server, so all of your data
        (items, photos, receipts, bins, and reminders) is stored only on your device.
      </p>
      <p>To delete specific records, delete them inside the app.</p>
      <p>
        To delete everything, open Android Settings &gt; Apps &gt; RoomRoster &gt; Storage and tap Clear storage
        (or Clear data), or uninstall the app. This permanently removes all RoomRoster data from the device.
      </p>
      <p>
        ZIP backups you exported yourself are files you control. Delete them wherever you saved them.
      </p>
      <p>
        Because we never receive your data, we have nothing to delete on our side. Questions:
        <a href="mailto:homekeepersupport1@gmail.com">homekeepersupport1@gmail.com</a>
      </p>

      <h2>Camera permission</h2>
      <p>
        The Android app asks for camera permission strictly on-device for two jobs: reading appliance and paint
        labels with on-device OCR, and scanning storage-bin QR codes. Photos used for scanning are processed on
        the phone. RoomRoster does not upload camera images.
      </p>

      <h2>Purchases</h2>
      <p>
        RoomRoster is free to try. The Android app can unlock Lifetime Pro with a one-time purchase
        (<code>homekeeper_pro_lifetime</code>) handled solely through Google Play Billing. Google processes the
        payment. RoomRoster does not receive your card number. ZIP export and restore stay free on every tier.
      </p>

      <h2>Backups you export</h2>
      <p>
        When you export a ZIP, you choose where that file goes, such as Files, Drive, or email. That share sheet
        is controlled by Android or your browser. RoomRoster does not keep a copy on a RoomRoster server.
      </p>

      <h2>Children</h2>
      <p>RoomRoster is a household utility and is not directed at children under 13.</p>

      <h2>Contact</h2>
      <p>
        Questions about this policy:
        <a href="mailto:homekeepersupport1@gmail.com">homekeepersupport1@gmail.com</a>
      </p>
""".rstrip() + "\n"


def rel(depth: int, path: str) -> str:
    prefix = "../" * depth
    return prefix + path if path else (prefix or "./")


def faq_html(items: list[tuple[str, str]]) -> str:
    blocks = []
    for q, a in items:
        blocks.append(
            f"<details><summary>{q}</summary><p>{a}</p></details>"
        )
    return '<div class="faq">' + "\n".join(blocks) + "</div>"


def faq_ld(items: list[tuple[str, str]]) -> str:
    data = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": a},
            }
            for q, a in items
        ],
    }
    return (
        '<script type="application/ld+json">'
        + json.dumps(data, ensure_ascii=True)
        + "</script>"
    )


def software_ld() -> str:
    data = {
        "@context": "https://schema.org",
        "@type": "SoftwareApplication",
        "name": "RoomRoster",
        "operatingSystem": "Android",
        "applicationCategory": "LifestyleApplication",
        "offers": {
            "@type": "Offer",
            "price": "0",
            "priceCurrency": "USD",
            "description": "Free tier with 10 items and 3 bins. RoomRoster Pro Lifetime is a one-time $9.99 in-app purchase.",
        },
        "downloadUrl": PLAY,
        "url": BASE,
    }
    return (
        '<script type="application/ld+json">'
        + json.dumps(data, ensure_ascii=True)
        + "</script>"
    )


NAV = [
    ("", "Home"),
    ("home-inventory-app/", "Inventory"),
    ("best-home-inventory-app/", "Compare"),
    ("privacy/", "Privacy Policy"),
]


def header(depth: int) -> str:
    links = []
    for path, label in NAV:
        href = rel(depth, path) if path else rel(depth, "")
        links.append(f'<a href="{href}">{label}</a>')
    links.append(f'<a class="play-link" href="{PLAY}">Get it on Google Play</a>')
    home = rel(depth, "")
    return f"""
  <a class="skip" href="#content">Skip to content</a>
  <header class="site-header">
    <div class="header-inner">
      <a class="logo" href="{home}"><span class="logo-mark">RR</span> RoomRoster</a>
      <nav class="nav" aria-label="Primary">{"".join(links)}</nav>
    </div>
  </header>
"""


def footer(depth: int) -> str:
    def a(path: str, label: str) -> str:
        return f'<li><a href="{rel(depth, path)}">{label}</a></li>'

    privacy = rel(depth, "privacy/")
    root_policy = rel(depth, "") + "#privacy"
    return f"""
  <footer class="site-footer">
    <div class="footer-inner">
      <p><strong>Privacy Policy</strong> — Google Play uses this site as RoomRoster’s privacy URL. Read the full policy at <a href="{privacy}">/privacy/</a> or on the <a href="{root_policy}">landing page</a>.</p>
      <a class="footer-privacy" href="{privacy}">Read the RoomRoster Privacy Policy</a>
      <div class="footer-grid">
        <div>
          <h2>RoomRoster</h2>
          <p>Offline-first home inventory and home records for Android. No account. No cloud. Data stays on the device.</p>
          <p><a href="{PLAY}">Get RoomRoster on Google Play</a></p>
        </div>
        <div>
          <h2>Guides</h2>
          <ul>
            {a("home-inventory-app/", "Home inventory app")}
            {a("home-maintenance-tracker/", "Home maintenance tracker")}
            {a("paint-color-tracker/", "Paint color tracker")}
            {a("storage-bin-qr-labels/", "Storage bin QR labels")}
            {a("warranty-receipt-tracker/", "Warranty and receipt tracker")}
            {a("home-inventory-for-insurance/", "Home inventory for insurance")}
          </ul>
        </div>
        <div>
          <h2>Comparisons</h2>
          <ul>
            {a("best-home-inventory-app/", "Best home inventory app")}
            {a("sortly-alternative/", "Sortly alternative")}
            {a("encircle-alternative/", "Encircle alternative")}
            {a("homezada-alternative/", "HomeZada alternative")}
            {a("nest-egg-alternative/", "Nest Egg alternative")}
            {a("centriq-alternative/", "Centriq alternative")}
          </ul>
        </div>
        <div>
          <h2>Support</h2>
          <ul>
            <li><a href="{privacy}">Privacy Policy</a></li>
            <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
            <li>Developer: LawnQuoteFlow</li>
          </ul>
        </div>
      </div>
    </div>
  </footer>
"""


def page(
    *,
    depth: int,
    path: str,
    title: str,
    description: str,
    body: str,
    extra_head: str = "",
    canonical: str | None = None,
) -> str:
    canon = canonical or (BASE + path)
    css = rel(depth, "css/styles.css")
    icon = rel(depth, "favicon.svg")
    og = BASE + "og-image.png"
    verification = ""
    if path == "":
        verification = '    <meta name="google-site-verification" content="VF0kBOx4XhaMprqkeA2p9FTYyh4H_VaLVBOBfZrzWWo" />\n'
    return f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
{verification}    <title>{title}</title>
    <meta name="description" content="{description}" />
    <link rel="canonical" href="{canon}" />
    <meta property="og:type" content="website" />
    <meta property="og:site_name" content="RoomRoster" />
    <meta property="og:title" content="{title}" />
    <meta property="og:description" content="{description}" />
    <meta property="og:url" content="{canon}" />
    <meta property="og:image" content="{og}" />
    <meta name="twitter:card" content="summary_large_image" />
    <meta name="twitter:title" content="{title}" />
    <meta name="twitter:description" content="{description}" />
    <link rel="icon" href="{icon}" type="image/svg+xml" />
    <link rel="stylesheet" href="{css}" />
    {extra_head}
  </head>
  <body>
    {header(depth)}
    <main id="content">
      {body}
    </main>
    {footer(depth)}
  </body>
</html>
"""


def write(path: str, html: str) -> None:
    dest = ROOT / path
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(html, encoding="utf-8")


def related(depth: int, links: list[tuple[str, str]]) -> str:
    bits = [f'<a href="{rel(depth, p)}">{label}</a>' for p, label in links]
    return '<p class="related">' + " ".join(bits) + "</p>"


LANDING_FAQ = [
    (
        "Does RoomRoster need an account or internet?",
        "No. RoomRoster is offline-first. There is no RoomRoster account and no RoomRoster cloud. Rooms, items, photos, and backups stay on the Android device.",
    ),
    (
        "What is free, and what does Pro cost?",
        "The free tier includes 10 items and 3 storage bins. ZIP backup and export stay free forever. RoomRoster Pro Lifetime is a one-time $9.99 in-app purchase on Google Play.",
    ),
    (
        "Can I keep paint colors, filters, warranties, and receipts?",
        "Yes. RoomRoster tracks rooms and items, paint colors, HVAC and air filters, appliances, warranties, receipts, and manuals, plus storage bins with printable QR labels.",
    ),
    (
        "Where is the privacy policy?",
        "The full RoomRoster privacy policy is on this page and at https://deftonez42.github.io/homekeeper-privacy/privacy/. Data stays on the device: no ads and no analytics.",
    ),
]


def landing() -> str:
    d = 0
    body = f"""
      <section class="hero">
        <div class="wrap hero-grid">
          <div>
            <p class="eyebrow">Android home inventory</p>
            <h1>RoomRoster keeps the house binder on your phone</h1>
            <p class="lede">An offline-first home inventory and home records app for rooms, paint colors, filters, appliances, warranties, receipts, manuals, and storage bins. No account. No cloud. Formerly HomeKeeper.</p>
            <div class="cta-row">
              <a class="btn btn-primary" href="{PLAY}">Get it on Google Play</a>
              <a class="btn btn-secondary" href="#pricing">See pricing</a>
            </div>
            <p class="note">Free to try: 10 items and 3 bins. ZIP backup and export stay free forever.</p>
          </div>
          <aside class="hero-card">
            <h2>What stays on the device</h2>
            <ul>
              <li>Rooms, items, photos, and search</li>
              <li>Paint colors and HVAC / air filters</li>
              <li>Warranties, receipts, and manuals</li>
              <li>On-device OCR for labels</li>
              <li>Printable QR labels for storage bins</li>
            </ul>
          </aside>
        </div>
      </section>

      <section class="section" id="features">
        <div class="wrap">
          <div class="section-head">
            <p class="eyebrow">Features</p>
            <h2>Built for the records a house actually needs</h2>
          </div>
          <div class="grid-3">
            <article class="card"><h3>Rooms and items</h3><p>Walk the house room by room. Keep photos, model numbers, serials, and notes with each item, then search when you need a detail fast.</p></article>
            <article class="card"><h3>Paint, filters, appliances</h3><p>Save paint colors for the next hardware-store run. Track HVAC and air filters, appliances, and the maintenance details that usually live on a sticky note.</p></article>
            <article class="card"><h3>Warranties and receipts</h3><p>Attach receipts and manuals, and keep warranty dates with the appliance they belong to so a repair or claim does not start with a drawer search.</p></article>
            <article class="card"><h3>On-device OCR</h3><p>Use the camera to read appliance and paint labels on the phone. Scanning stays on-device; RoomRoster does not upload camera images.</p></article>
            <article class="card"><h3>Storage bins and QR labels</h3><p>Pack holiday lights, camping gear, and attic bins, then print QR labels. Scan a bin later to see what you stored without opening every box.</p></article>
            <article class="card"><h3>ZIP backup, free forever</h3><p>Export a ZIP with your records and restore it later. Export and restore stay free on every tier. You choose where the file goes.</p></article>
          </div>
        </div>
      </section>

      <section class="section" id="pricing">
        <div class="wrap">
          <div class="section-head">
            <p class="eyebrow">Pricing</p>
            <h2>Free to start. Pay once if you need more room.</h2>
          </div>
          <div class="grid-2">
            <article class="card price-card">
              <h3>Free</h3>
              <p class="price">$0</p>
              <p>10 items and 3 storage bins. Search, rooms, and ZIP backup/export included. No ads.</p>
            </article>
            <article class="card price-card">
              <h3>RoomRoster Pro Lifetime</h3>
              <p class="price">$9.99 once</p>
              <p>One-time Google Play in-app purchase. No subscription. Unlocks the paid tier for households that outgrow the free limits.</p>
            </article>
          </div>
        </div>
      </section>

      <section class="section">
        <div class="wrap">
          <div class="section-head">
            <p class="eyebrow">Guides</p>
            <h2>Start with the job you came to do</h2>
          </div>
          {related(d, [
            ("home-inventory-app/", "Home inventory app"),
            ("home-maintenance-tracker/", "Home maintenance tracker"),
            ("paint-color-tracker/", "Paint color tracker"),
            ("storage-bin-qr-labels/", "Storage bin QR labels"),
            ("warranty-receipt-tracker/", "Warranty and receipt tracker"),
            ("home-inventory-for-insurance/", "Home inventory for insurance"),
            ("best-home-inventory-app/", "Compare home inventory apps"),
          ])}
        </div>
      </section>

      <section class="section" id="faq">
        <div class="wrap">
          <div class="section-head">
            <p class="eyebrow">FAQ</p>
            <h2>Questions people ask before they install</h2>
          </div>
          {faq_html(LANDING_FAQ)}
        </div>
      </section>

      <section class="section" id="privacy">
        <div class="wrap">
          <p class="eyebrow">Privacy Policy</p>
          <p>Google Play uses <a href="{BASE}">https://deftonez42.github.io/homekeeper-privacy/</a> as the RoomRoster privacy URL. The full policy is below and on the dedicated <a href="privacy/">Privacy Policy page</a>.</p>
          <article class="privacy-block">
            {PRIVACY_INNER}
          </article>
        </div>
      </section>
    """
    return page(
        depth=0,
        path="",
        title="RoomRoster — Offline home inventory app for Android",
        description="RoomRoster is an offline-first Android home inventory and home records app. Track rooms, paint, filters, warranties, receipts, and QR storage bins. No account, no cloud. Free tier; Pro Lifetime $9.99.",
        body=body,
        extra_head=faq_ld(LANDING_FAQ) + software_ld(),
        canonical=BASE,
    )


def privacy_page() -> str:
    body = f"""
      <section class="page-hero">
        <div class="wrap">
          <p class="note"><a href="../">RoomRoster home</a> · The same policy text is also published on the <a href="../#privacy">landing page</a>.</p>
          <article class="privacy-block">
            {PRIVACY_INNER}
          </article>
        </div>
      </section>
    """
    return page(
        depth=1,
        path="privacy/",
        title="RoomRoster — Privacy Policy",
        description="RoomRoster privacy policy: all app data stays 100% locally on the device. No accounts, no cloud servers, no ads, and no analytics.",
        body=body,
    )


COMPARE_NOTE = (
    "Competitor pricing and plan facts on this page were taken from official public pages in December 2026. "
    "Plans change. Confirm current prices on the vendor’s own site before you buy."
)


def comparison_page(
    *,
    slug: str,
    title: str,
    description: str,
    h1: str,
    lede: str,
    sections: str,
    faq: list[tuple[str, str]],
    sources: list[tuple[str, str]],
) -> str:
    source_items = "".join(
        f'<li><a href="{url}">{label}</a></li>' for label, url in sources
    )
    others = [
        ("best-home-inventory-app/", "All comparisons"),
        ("sortly-alternative/", "Sortly"),
        ("encircle-alternative/", "Encircle"),
        ("homezada-alternative/", "HomeZada"),
        ("nest-egg-alternative/", "Nest Egg"),
        ("centriq-alternative/", "Centriq"),
        ("home-inventory-app/", "Home inventory guide"),
    ]
    others = [(p, l) for p, l in others if p != slug]
    body = f"""
      <section class="page-hero">
        <div class="wrap">
          <p class="eyebrow">Comparison</p>
          <h1>{h1}</h1>
          <p class="lede">{lede}</p>
          <div class="cta-row">
            <a class="btn btn-primary" href="{PLAY}">Get RoomRoster on Google Play</a>
            <a class="btn btn-secondary" href="../best-home-inventory-app/">See all five comparisons</a>
          </div>
          <p class="source-note">{COMPARE_NOTE}</p>
        </div>
      </section>
      <section class="section"><div class="wrap">{sections}</div></section>
      <section class="section">
        <div class="wrap">
          <h2>Sources checked in December 2026</h2>
          <ul>{source_items}</ul>
        </div>
      </section>
      <section class="section">
        <div class="wrap">
          <h2>FAQ</h2>
          {faq_html(faq)}
        </div>
      </section>
      <section class="section">
        <div class="wrap">
          <h2>Related pages</h2>
          {related(1, others)}
        </div>
      </section>
    """
    return page(
        depth=1,
        path=slug,
        title=title,
        description=description,
        body=body,
        extra_head=faq_ld(faq),
    )


def sortly() -> str:
    faq = [
        (
            "Is Sortly a home inventory app?",
            "Sortly’s official site describes inventory management software for businesses and teams that track items, assets, and materials. Households sometimes use inventory tools at home, but Sortly’s public pages are written for business operations.",
        ),
        (
            "How much does Sortly cost?",
            "As listed on sortly.com/pricing in December 2026: Free is $0/month; Advanced is $49/month or $24/month billed yearly at $288/year for new-customer first-year pricing; Ultra is $149/month or $74/month yearly at $888/year; Premium is $299/month or $149/month yearly at $1,788/year. Enterprise is quoted. Confirm on Sortly’s site.",
        ),
        (
            "When is RoomRoster a better fit?",
            "RoomRoster is built as an offline Android home records app: rooms, paint, filters, warranties, receipts, and storage-bin QR labels, with no account and no cloud. It is not a team inventory, purchasing, or job-tracking system.",
        ),
    ]
    sections = """
          <div class="panel">
            <h2>What each product is for</h2>
            <p>Sortly’s homepage describes an inventory management app that tracks items, assets, and materials in real time for teams on the move. Public feature pages list barcode and QR scanning, label generation, offline mobile access with later sync, jobs, alerts, pick lists, stock counts, purchase orders, and reports.</p>
            <p>RoomRoster is an offline-first home inventory and home records app for Android. It keeps rooms and items, paint colors, HVAC filters, appliances, warranties, receipts, manuals, and storage bins on the device. There is no RoomRoster account and no cloud sync.</p>
          </div>
          <h2>Sortly pricing listed in December 2026</h2>
          <div class="table-wrap">
            <table>
              <thead><tr><th>Plan</th><th>Listed price</th><th>Listed limits and notes</th></tr></thead>
              <tbody>
                <tr><td>Free</td><td>$0 USD/mo</td><td>100 unique items, 1 user license, 2 active jobs</td></tr>
                <tr><td>Advanced</td><td>$49/mo, or $24/mo billed yearly at $288/yr</td><td>500 unique items, 2 users, 5 active jobs, unlimited QR code label creation. Sortly notes the 50% yearly discount applies to the first year of new customer subscriptions; after that a 20% yearly discount applies.</td></tr>
                <tr><td>Ultra</td><td>$149/mo, or $74/mo billed yearly at $888/yr</td><td>2,000 unique items, 5 users, 10 active jobs, unlimited QR and barcode labels, purchase orders. Same first-year yearly discount note.</td></tr>
                <tr><td>Premium</td><td>$299/mo, or $149/mo billed yearly at $1,788/yr</td><td>5,000 unique items, 8 users, 15 active jobs, custom role permissions, QuickBooks Online integration. Same first-year yearly discount note.</td></tr>
                <tr><td>Enterprise</td><td>Custom quote</td><td>10,000+ unique items, 12+ users, unlimited active jobs, API and webhooks</td></tr>
              </tbody>
            </table>
          </div>
          <p class="source-note">Source: <a href="https://www.sortly.com/pricing/">https://www.sortly.com/pricing/</a>, checked December 2026. Paid plans list a 14-day free trial; Sortly says a credit card is required to start a trial.</p>
          <h2>RoomRoster pricing</h2>
          <p>RoomRoster is free for 10 items and 3 bins. ZIP export and restore stay free forever. RoomRoster Pro Lifetime is a one-time $9.99 in-app purchase on Google Play.</p>
          <h2>Side-by-side facts</h2>
          <div class="table-wrap">
            <table>
              <thead><tr><th>Topic</th><th>RoomRoster</th><th>Sortly, from official pages</th></tr></thead>
              <tbody>
                <tr><td>Primary audience</td><td>Household home records on Android</td><td>Business inventory for teams</td></tr>
                <tr><td>Account / cloud</td><td>No account, no RoomRoster cloud</td><td>Team inventory with user licenses and automatic sync listed on the features pages</td></tr>
                <tr><td>QR labels</td><td>Printable QR labels for storage bins</td><td>QR label creation listed on Advanced and above; barcode labels on Ultra and above</td></tr>
                <tr><td>Home-specific records</td><td>Paint colors, HVAC filters, warranties, receipts, manuals</td><td>Custom fields, folders, tags, photos, and date-based alerts for inventory and assets</td></tr>
                <tr><td>Price model</td><td>Free tier; $9.99 one-time Pro</td><td>Free plan plus monthly or yearly subscriptions</td></tr>
              </tbody>
            </table>
          </div>
          <div class="grid-2" style="margin-top:16px">
            <article class="card"><h3>Choose Sortly if</h3><p>You need multi-user business inventory, jobs, purchase orders, stock counts, or integrations listed on Sortly’s site.</p></article>
            <article class="card"><h3>Choose RoomRoster if</h3><p>You want a private Android house binder for rooms, paint, filters, warranties, receipts, and labeled storage bins, without creating an account.</p></article>
          </div>
    """
    return comparison_page(
        slug="sortly-alternative/",
        title="Sortly alternative for home inventory — RoomRoster",
        description="A factual Sortly alternative comparison for households. Sortly pricing from sortly.com as of December 2026, versus RoomRoster’s offline Android home records app.",
        h1="A Sortly alternative for home records, not warehouse inventory",
        lede="Sortly is business inventory software. RoomRoster is an offline Android app for household rooms, paint, filters, warranties, receipts, and storage bins.",
        sections=sections,
        faq=faq,
        sources=[
            ("Sortly pricing", "https://www.sortly.com/pricing/"),
            ("Sortly homepage", "https://www.sortly.com/"),
            ("Sortly features", "https://www.sortly.com/features/"),
            ("Sortly QR coding", "https://www.sortly.com/features/qr-coding-for-inventory-management/"),
        ],
    )


def encircle() -> str:
    faq = [
        (
            "Is Encircle a consumer home inventory app?",
            "Encircle’s official site describes restoration field documentation: photos, drying logs, contents inventories, pack-outs, scopes, and estimates for restoration shops.",
        ),
        (
            "How much does Encircle cost?",
            "As listed on getencircle.com/pricing in December 2026: Field Documentation starts at $285/mo billed monthly on a 12-month contract; Field Documentation plus Scope to Estimate is listed at $583/mo. Pricing scales with jobs per year. Confirm on Encircle’s site.",
        ),
        (
            "Can a homeowner use RoomRoster for insurance photos?",
            "RoomRoster can keep household photos, receipts, serials, and a ZIP export on the device. It does not produce restoration contents reports, schedules of loss, or Xactimate estimates.",
        ),
    ]
    sections = """
          <div class="panel">
            <h2>What each product is for</h2>
            <p>Encircle’s homepage describes restoration field documentation through estimating. Official contents pages describe photographing and inventorying personal property on a job, QR scan-to-pack for pack-outs, and contents reports for adjusters, carriers, and property owners.</p>
            <p>RoomRoster is a household Android app. It stores rooms, items, paint, filters, warranties, receipts, manuals, and storage bins on the device, with no account and no cloud.</p>
          </div>
          <h2>Encircle pricing listed in December 2026</h2>
          <div class="table-wrap">
            <table>
              <thead><tr><th>Plan</th><th>Listed price</th><th>Listed notes</th></tr></thead>
              <tbody>
                <tr><td>Field Documentation</td><td>$285/mo, billed monthly</td><td>Photos, videos, 360, notes, drying logs, contents inventories and pack-outs, job events, payments, e-signatures. Unlimited users and storage. 12-month contract.</td></tr>
                <tr><td>Field Documentation + Scope to Estimate</td><td>$583/mo, billed monthly</td><td>Everything in Field Documentation, plus AI-generated IICRC-aligned scopes and one-click export to Xactimate. The pricing page also showed a promotional banner with its own dates; confirm the current figure on Encircle’s site.</td></tr>
                <tr><td>Higher job volume</td><td>See their site</td><td>Encircle says pricing scales with jobs per year and moves to custom pricing above 600 jobs a year.</td></tr>
                <tr><td>Floor Plan add-on</td><td>Pay-as-you-go listed at $29 per floor plan</td><td>Subscription packs are described as depending on the Field Documentation tier.</td></tr>
              </tbody>
            </table>
          </div>
          <p class="source-note">Source: <a href="https://www.getencircle.com/pricing/">https://www.getencircle.com/pricing/</a>, checked December 2026. Encircle states plans run on a 12-month term, billed monthly or annually, and that paying annually includes one month of Field Documentation free.</p>
          <h2>RoomRoster pricing</h2>
          <p>Free for 10 items and 3 bins. Pro Lifetime is $9.99 once. ZIP export stays free.</p>
          <h2>Side-by-side facts</h2>
          <div class="table-wrap">
            <table>
              <thead><tr><th>Topic</th><th>RoomRoster</th><th>Encircle, from official pages</th></tr></thead>
              <tbody>
                <tr><td>Primary audience</td><td>Homeowners and renters keeping household records</td><td>Restoration shops documenting jobs</td></tr>
                <tr><td>Contents / inventory</td><td>Room-by-room home inventory and storage bins</td><td>Contents inventories, pack-outs, box tracking, and claim reports</td></tr>
                <tr><td>Offline use</td><td>Offline-first; data stays on the device</td><td>Official pages say field capture works offline and syncs later</td></tr>
                <tr><td>Price model</td><td>Free tier; $9.99 one-time Pro</td><td>Monthly business subscription on a 12-month contract</td></tr>
              </tbody>
            </table>
          </div>
          <div class="grid-2" style="margin-top:16px">
            <article class="card"><h3>Choose Encircle if</h3><p>You run restoration jobs and need the field documentation, contents, and estimating workflow described on Encircle’s site.</p></article>
            <article class="card"><h3>Choose RoomRoster if</h3><p>You want a private household binder on Android for everyday home records, not a restoration job platform.</p></article>
          </div>
    """
    return comparison_page(
        slug="encircle-alternative/",
        title="Encircle alternative for household inventory — RoomRoster",
        description="Encircle is restoration documentation software. Compare official Encircle pricing from December 2026 with RoomRoster, an offline Android home inventory app.",
        h1="An Encircle alternative for household records",
        lede="Encircle is built for restoration shops. RoomRoster is a private Android home inventory and home records app for the house itself.",
        sections=sections,
        faq=faq,
        sources=[
            ("Encircle pricing", "https://www.getencircle.com/pricing/"),
            ("Encircle homepage", "https://www.getencircle.com/"),
            ("Encircle contents", "https://www.getencircle.com/solutions/contents/"),
        ],
    )


def homezada() -> str:
    faq = [
        (
            "Is HomeZada free?",
            "HomeZada’s homeowner pricing page lists an Essentials plan that is free and includes home inventory, home documents, a contact list, a news feed, and limited AI allowances. Premium and Deluxe are paid.",
        ),
        (
            "How much does HomeZada Premium cost?",
            "As listed on homezada.com/homeowners/pricing in December 2026: Premium is $118 per year or $21.98 per month. Deluxe is $218 per year. Confirm on HomeZada’s site.",
        ),
        (
            "Does RoomRoster include maintenance reminders and finances?",
            "RoomRoster tracks home records such as filters, appliances, warranties, receipts, and paint. HomeZada’s paid plans list a broader home management set, including maintenance, remodel projects, finances, reports, and AI features.",
        ),
    ]
    sections = """
          <div class="panel">
            <h2>What each product is for</h2>
            <p>HomeZada’s homepage describes a home management app that organizes inventory, maintenance, projects, and finances. Official inventory pages describe photos, receipts, documents, manuals, warranties, and PDF reports for insurance. HomeZada uses homeowner accounts; the pricing FAQ says family members can be invited with their own login.</p>
            <p>RoomRoster is offline-first on Android. There is no RoomRoster account and no cloud. It focuses on rooms, items, paint, filters, appliances, warranties, receipts, manuals, and QR storage bins.</p>
          </div>
          <h2>HomeZada homeowner pricing listed in December 2026</h2>
          <div class="table-wrap">
            <table>
              <thead><tr><th>Plan</th><th>Listed price</th><th>Listed features</th></tr></thead>
              <tbody>
                <tr><td>Essentials</td><td>Free</td><td>Home inventory, home documents, contact list, news feed, 10 Homeowner AI chats, 5 Visual Design AI photos</td></tr>
                <tr><td>Premium</td><td>$118/yr or $21.98/month</td><td>Home maintenance, remodel projects, home finances, reports and dashboards, videos and recognition AI, 250 AI chats per month, 50 Visual Design AI photos per month, plus Essentials features</td></tr>
                <tr><td>Deluxe</td><td>$218/yr</td><td>Up to 2 properties, 500 AI chats per month, 100 Visual Design AI photos per month, home marketing, plus Premium features</td></tr>
                <tr><td>Add-ons</td><td>See pricing page</td><td>Each Deluxe property above 2 listed at $98 per year; other add-ons include extra AI credits, publishing a Zada File ($75), and transferring data to a buyer ($99)</td></tr>
              </tbody>
            </table>
          </div>
          <p class="source-note">Source: <a href="https://www.homezada.com/homeowners/pricing/">https://www.homezada.com/homeowners/pricing/</a>, checked December 2026.</p>
          <h2>RoomRoster pricing</h2>
          <p>Free for 10 items and 3 bins. Pro Lifetime is a one-time $9.99 purchase. ZIP export stays free. No subscription.</p>
          <h2>Side-by-side facts</h2>
          <div class="table-wrap">
            <table>
              <thead><tr><th>Topic</th><th>RoomRoster</th><th>HomeZada, from official pages</th></tr></thead>
              <tbody>
                <tr><td>Account</td><td>No account</td><td>Homeowner account; family invites listed on the pricing FAQ</td></tr>
                <tr><td>Inventory</td><td>Rooms, items, photos, search, bins</td><td>Home inventory on the free Essentials plan</td></tr>
                <tr><td>Maintenance and finances</td><td>Home records such as filters, appliances, warranties, receipts</td><td>Maintenance, projects, and finances listed on Premium</td></tr>
                <tr><td>Price model</td><td>$9.99 one-time Pro</td><td>Free Essentials; paid monthly or yearly plans</td></tr>
              </tbody>
            </table>
          </div>
          <div class="grid-2" style="margin-top:16px">
            <article class="card"><h3>Choose HomeZada if</h3><p>You want a cloud home-management account with the maintenance, project, finance, and AI tools listed on HomeZada’s site.</p></article>
            <article class="card"><h3>Choose RoomRoster if</h3><p>You want household inventory and records to stay on the Android phone, with a one-time Pro unlock and free ZIP export.</p></article>
          </div>
    """
    return comparison_page(
        slug="homezada-alternative/",
        title="HomeZada alternative — offline RoomRoster home records",
        description="Compare HomeZada’s official December 2026 homeowner pricing with RoomRoster, an offline Android home inventory and home records app with no account.",
        h1="A HomeZada alternative that stays on the phone",
        lede="HomeZada is a cloud home management platform. RoomRoster keeps household inventory and records on the Android device, with no account and no cloud.",
        sections=sections,
        faq=faq,
        sources=[
            ("HomeZada homeowner pricing", "https://www.homezada.com/homeowners/pricing/"),
            ("HomeZada homepage", "https://www.homezada.com/"),
            ("HomeZada home inventory", "https://www.homezada.com/homeowners/home-inventory/"),
            ("HomeZada FAQ", "https://www.homezada.com/faq"),
        ],
    )


def nestegg() -> str:
    faq = [
        (
            "Does Nest Egg have a free plan?",
            "Yes. Nest Egg’s pricing page lists a free Nest Egg Cloud Web plan for up to 100 items in the browser, and a free mobile plan for up to 100 items on one device. Nest Egg’s home inventory page also lists Nest Egg Lite as a free home app with up to 25 items.",
        ),
        (
            "How much does Nest Egg Cloud cost?",
            "As listed on nestegg.cloud/pricing in December 2026: Web Advanced is $31.99/month or $340.99/year; Web Premium is $89.99/month or $958.99/year. Google Play mobile plans range from free to Professional at $15.99/month or $169.99/year. Confirm store prices on Google Play.",
        ),
        (
            "Does RoomRoster sync across devices?",
            "No. RoomRoster keeps data on the Android device. You can export a ZIP backup yourself. Nest Egg Cloud’s official pages describe cloud sync, which is a different design.",
        ),
    ]
    sections = """
          <div class="panel">
            <h2>What each product is for</h2>
            <p>Nest Egg’s official home inventory page describes cataloging belongings with barcode lookup, rooms and locations, photos and receipts, warranty alerts, manuals, QR or barcode labels for boxes, and reports. Nest Egg Cloud stores inventory in the cloud and syncs it. The same site also lists separate Nest Egg home apps; see <a href="https://nestegg.cloud/home-inventory/">nestegg.cloud/home-inventory</a> for those products and current platform details.</p>
            <p>RoomRoster is an offline Android home inventory and home records app. It adds household-specific records such as paint colors and HVAC filters, plus on-device OCR and printable bin QR labels. Data stays on the device.</p>
          </div>
          <h2>Nest Egg pricing listed in December 2026</h2>
          <h3>Nest Egg Cloud web plans</h3>
          <div class="table-wrap">
            <table>
              <thead><tr><th>Plan</th><th>Listed price</th><th>Listed limits</th></tr></thead>
              <tbody>
                <tr><td>Free Web</td><td>$0.00</td><td>Up to 100 items, browser access, no credit card needed</td></tr>
                <tr><td>Advanced</td><td>$31.99/month or $340.99/year</td><td>Up to 2,500 items, 3 accounts, apps on up to 3 devices, labels, reports, 10 custom fields</td></tr>
                <tr><td>Premium</td><td>$89.99/month or $958.99/year</td><td>Up to 7,000 items, 6 accounts, apps on up to 6 devices, 20 custom fields</td></tr>
                <tr><td>Enterprise</td><td>Custom</td><td>10,000+ items, 10+ accounts and devices</td></tr>
              </tbody>
            </table>
          </div>
          <h3>Nest Egg Cloud mobile plans billed through Google Play</h3>
          <div class="table-wrap">
            <table>
              <thead><tr><th>Plan</th><th>Listed price</th><th>Listed limits</th></tr></thead>
              <tbody>
                <tr><td>Free</td><td>$0.00</td><td>Up to 100 items, 1 device</td></tr>
                <tr><td>Starter</td><td>$11.99/year</td><td>Up to 150 items, 2 devices, export data</td></tr>
                <tr><td>Basic</td><td>$23.99/year</td><td>Up to 300 items, 2 devices, export data</td></tr>
                <tr><td>Standard</td><td>$3.99/month or $42.99/year</td><td>Up to 600 items, 2 devices, reports, tags, sale history</td></tr>
                <tr><td>Enhanced</td><td>$7.99/month or $85.99/year</td><td>Up to 1,000 items, 3 devices, labels and stock transfer</td></tr>
                <tr><td>Professional</td><td>$15.99/month or $169.99/year</td><td>Up to 2,000 items, 3 devices, 2 accounts, custom fields, documents</td></tr>
              </tbody>
            </table>
          </div>
          <p>Nest Egg’s home inventory page lists Nest Egg Lite as free for up to 25 items and Nest Egg as a one-time $6.99 purchase. That page describes those two apps’ platform availability; see the official page for current details. Nest Egg says mobile prices are estimates and Google Play shows the final price.</p>
          <p class="source-note">Sources: <a href="https://nestegg.cloud/pricing/">https://nestegg.cloud/pricing/</a> and <a href="https://nestegg.cloud/home-inventory/">https://nestegg.cloud/home-inventory/</a>, checked December 2026. Paid plans list a 2-week free trial.</p>
          <h2>RoomRoster pricing</h2>
          <p>Free for 10 items and 3 bins. Pro Lifetime is $9.99 once. No subscription. ZIP export stays free.</p>
          <h2>Side-by-side facts</h2>
          <div class="table-wrap">
            <table>
              <thead><tr><th>Topic</th><th>RoomRoster</th><th>Nest Egg, from official pages</th></tr></thead>
              <tbody>
                <tr><td>Storage</td><td>On-device only; no RoomRoster cloud</td><td>Nest Egg Cloud syncs and backs up in the cloud</td></tr>
                <tr><td>Item entry</td><td>Manual entry plus on-device OCR for labels</td><td>Barcode lookup is a featured Nest Egg workflow</td></tr>
                <tr><td>Labels</td><td>Printable QR labels for storage bins</td><td>QR and barcode labels listed; print labels start on certain paid plans</td></tr>
                <tr><td>Price model</td><td>$9.99 one-time Pro</td><td>Free tiers plus subscriptions for Nest Egg Cloud; separate home-app pricing on the home inventory page</td></tr>
              </tbody>
            </table>
          </div>
          <div class="grid-2" style="margin-top:16px">
            <article class="card"><h3>Choose Nest Egg if</h3><p>You want barcode lookup, cloud sync, family sharing, or the plan options listed on nestegg.cloud.</p></article>
            <article class="card"><h3>Choose RoomRoster if</h3><p>You want household records to stay on one Android phone, including paint, filters, and bin QR labels, with a one-time Pro unlock.</p></article>
          </div>
    """
    return comparison_page(
        slug="nest-egg-alternative/",
        title="Nest Egg alternative — RoomRoster offline home inventory",
        description="Compare Nest Egg’s official December 2026 pricing with RoomRoster, an offline Android home inventory app with no account and no cloud.",
        h1="A Nest Egg alternative that keeps the inventory on the device",
        lede="Nest Egg offers barcode-based home inventory and optional cloud sync. RoomRoster is an offline Android house binder with no account.",
        sections=sections,
        faq=faq,
        sources=[
            ("Nest Egg pricing", "https://nestegg.cloud/pricing/"),
            ("Nest Egg home inventory", "https://nestegg.cloud/home-inventory/"),
        ],
    )


def centriq() -> str:
    faq = [
        (
            "Can you verify Centriq’s current price?",
            "No. In December 2026 we could not verify current Centriq plans or prices from an official public Centriq page. See their site, or any remaining official Centriq channel, for current status.",
        ),
        (
            "What was Centriq used for?",
            "People looking for a Centriq alternative are usually trying to keep appliance model numbers, manuals, warranties, receipts, and paint notes in one place. RoomRoster covers those household records on Android.",
        ),
        (
            "Is RoomRoster a cloud manual lookup service?",
            "RoomRoster stores the records you enter, including manuals and receipts you attach, on the device. It uses on-device OCR to help read labels. It does not operate a RoomRoster cloud catalog of manufacturer manuals.",
        ),
    ]
    sections = """
          <div class="panel">
            <h2>What we could verify in December 2026</h2>
            <p>This page is about Centriq, the home records app, not similarly named training companies. As of December 2026, current Centriq pricing and plan facts could not be verified from an official public page:</p>
            <ul>
              <li>The former product domain <a href="https://www.mycentriq.com/">mycentriq.com</a> did not present Centriq product or pricing pages when checked.</li>
              <li>The Google Play listing previously associated with package <code>com.centriqhome.centriq</code> returned not found.</li>
            </ul>
            <p>Because those official sources did not yield a current price list, this page does not quote Centriq plan prices. See their site.</p>
          </div>
          <h2>RoomRoster as a home records option</h2>
          <p>RoomRoster is an offline-first Android app for rooms and items, paint colors, HVAC filters, appliances, warranties, receipts, manuals, search, and storage bins with printable QR labels. On-device OCR can help read appliance and paint labels. There is no account and no cloud.</p>
          <h2>RoomRoster pricing</h2>
          <p>Free for 10 items and 3 bins. ZIP export and restore stay free forever. RoomRoster Pro Lifetime is a one-time $9.99 in-app purchase.</p>
          <h2>If you are replacing a home records app</h2>
          <div class="grid-2">
            <article class="card"><h3>Records to recapture</h3><p>Appliance brand, model, and serial; filter sizes; paint brand and color; warranty end dates; photos of receipts and manuals; which bin holds seasonal gear.</p></article>
            <article class="card"><h3>Keep a copy you control</h3><p>RoomRoster’s ZIP export is free on every tier. Store that file somewhere you choose, such as Files or Drive. RoomRoster does not keep a server copy.</p></article>
          </div>
    """
    return comparison_page(
        slug="centriq-alternative/",
        title="Centriq alternative for home records — RoomRoster",
        description="Looking for a Centriq alternative? Current Centriq pricing could not be verified from official pages in December 2026. RoomRoster keeps appliance, warranty, paint, and receipt records on Android.",
        h1="A Centriq alternative for appliance and home records",
        lede="If you used a home records app for manuals, warranties, paint, and receipts, RoomRoster keeps those details on your Android phone. Current Centriq prices could not be verified from an official page in December 2026.",
        sections=sections,
        faq=faq,
        sources=[
            ("Former Centriq domain checked December 2026", "https://www.mycentriq.com/"),
            ("Google Play listing checked December 2026", "https://play.google.com/store/apps/details?id=com.centriqhome.centriq"),
            ("RoomRoster on Google Play", PLAY),
        ],
    )


HUB_FAQ = [
    (
        "What is the best home inventory app?",
        "The best fit depends on the job. RoomRoster is for offline Android household records. HomeZada and Nest Egg publish broader or cloud inventory products. Sortly is business inventory software. Encircle is restoration documentation software.",
    ),
    (
        "Which of these keep data off a vendor cloud?",
        "RoomRoster stores data on the device and has no RoomRoster cloud. Nest Egg’s official pages describe both on-device home apps and Nest Egg Cloud. HomeZada, Sortly, and Encircle describe account-based online services.",
    ),
    (
        "Where do the competitor prices come from?",
        "From each vendor’s official public pages, checked in December 2026. Centriq’s current price could not be verified from an official page. Confirm every price on the vendor’s site.",
    ),
]


def hub() -> str:
    body = f"""
      <section class="page-hero">
        <div class="wrap">
          <p class="eyebrow">December 2026 comparison</p>
          <h1>Best home inventory app: RoomRoster compared with five alternatives</h1>
          <p class="lede">A factual hub for people choosing a home inventory or home records tool. Competitor prices come only from official public pages. If a price could not be verified, the page says so.</p>
          <p class="source-note">{COMPARE_NOTE}</p>
        </div>
      </section>
      <section class="section">
        <div class="wrap">
          <h2>Quick comparison</h2>
          <div class="table-wrap">
            <table>
              <thead>
                <tr><th>Product</th><th>What official pages say it is</th><th>Listed starting price, December 2026</th><th>Details</th></tr>
              </thead>
              <tbody>
                <tr><td>RoomRoster</td><td>Offline Android home inventory and home records</td><td>Free for 10 items and 3 bins; Pro Lifetime $9.99 once</td><td><a href="{PLAY}">Google Play</a></td></tr>
                <tr><td>Sortly</td><td>Business inventory software for teams</td><td>Free plan; paid plans from $49/mo or $24/mo billed yearly at $288/yr on first-year new-customer pricing</td><td><a href="../sortly-alternative/">Sortly alternative</a></td></tr>
                <tr><td>Encircle</td><td>Restoration field documentation and contents</td><td>Field Documentation listed at $285/mo on a 12-month contract</td><td><a href="../encircle-alternative/">Encircle alternative</a></td></tr>
                <tr><td>HomeZada</td><td>Home management: inventory, maintenance, projects, finances</td><td>Essentials free; Premium $118/yr or $21.98/month</td><td><a href="../homezada-alternative/">HomeZada alternative</a></td></tr>
                <tr><td>Nest Egg</td><td>Home inventory with barcode lookup; Cloud sync optional</td><td>Free Cloud plans up to 100 items; paid Cloud and mobile plans listed on nestegg.cloud/pricing</td><td><a href="../nest-egg-alternative/">Nest Egg alternative</a></td></tr>
                <tr><td>Centriq</td><td>Home records app people still search for</td><td>See their site — current official price could not be verified</td><td><a href="../centriq-alternative/">Centriq alternative</a></td></tr>
              </tbody>
            </table>
          </div>
        </div>
      </section>
      <section class="section">
        <div class="wrap grid-2">
          <article class="card"><h2>When RoomRoster fits</h2><p>You want rooms, paint, filters, warranties, receipts, manuals, and QR storage bins on an Android phone, with no account, no ads, and a free ZIP export.</p></article>
          <article class="card"><h2>When another tool may fit better</h2><p>You need team inventory and purchasing, restoration claim documentation, a cloud home-management suite, barcode catalog lookup, or multi-device sync. Those jobs match products described on the vendors’ own sites.</p></article>
        </div>
      </section>
      <section class="section">
        <div class="wrap">
          <h2>Read the full comparisons</h2>
          {related(1, [
            ("sortly-alternative/", "Sortly alternative"),
            ("encircle-alternative/", "Encircle alternative"),
            ("homezada-alternative/", "HomeZada alternative"),
            ("nest-egg-alternative/", "Nest Egg alternative"),
            ("centriq-alternative/", "Centriq alternative"),
            ("home-inventory-app/", "Home inventory app guide"),
            ("home-inventory-for-insurance/", "Home inventory for insurance"),
          ])}
        </div>
      </section>
      <section class="section">
        <div class="wrap">
          <h2>Official sources checked in December 2026</h2>
          <ul>
            <li><a href="https://www.sortly.com/pricing/">Sortly pricing</a></li>
            <li><a href="https://www.getencircle.com/pricing/">Encircle pricing</a></li>
            <li><a href="https://www.homezada.com/homeowners/pricing/">HomeZada homeowner pricing</a></li>
            <li><a href="https://nestegg.cloud/pricing/">Nest Egg pricing</a></li>
            <li><a href="https://nestegg.cloud/home-inventory/">Nest Egg home inventory</a></li>
            <li>Centriq: current official pricing could not be verified; see their site</li>
          </ul>
        </div>
      </section>
      <section class="section">
        <div class="wrap">
          <h2>FAQ</h2>
          {faq_html(HUB_FAQ)}
        </div>
      </section>
    """
    return page(
        depth=1,
        path="best-home-inventory-app/",
        title="Best home inventory app in 2026 — RoomRoster compared",
        description="Compare RoomRoster with Sortly, Encircle, HomeZada, Nest Egg, and Centriq. Competitor prices from official pages as of December 2026.",
        body=body,
        extra_head=faq_ld(HUB_FAQ),
    )


def keyword_page(
    *,
    slug: str,
    title: str,
    description: str,
    eyebrow: str,
    h1: str,
    lede: str,
    sections: str,
    faq: list[tuple[str, str]],
    more: list[tuple[str, str]],
) -> str:
    body = f"""
      <section class="page-hero">
        <div class="wrap">
          <p class="eyebrow">{eyebrow}</p>
          <h1>{h1}</h1>
          <p class="lede">{lede}</p>
          <div class="cta-row">
            <a class="btn btn-primary" href="{PLAY}">Get it on Google Play</a>
            <a class="btn btn-secondary" href="../">RoomRoster home</a>
          </div>
        </div>
      </section>
      <section class="section"><div class="wrap">{sections}</div></section>
      <section class="section">
        <div class="wrap">
          <h2>FAQ</h2>
          {faq_html(faq)}
        </div>
      </section>
      <section class="section">
        <div class="wrap">
          <h2>Keep going</h2>
          {related(1, more)}
        </div>
      </section>
    """
    return page(
        depth=1,
        path=slug,
        title=title,
        description=description,
        body=body,
        extra_head=faq_ld(faq),
    )


def home_inventory() -> str:
    faq = [
        (
            "What should a home inventory app store?",
            "At minimum: rooms, item names, photos, model and serial numbers, purchase notes, and a way to export the list. Households also benefit from paint, filters, warranties, receipts, and storage locations.",
        ),
        (
            "Is a spreadsheet enough?",
            "A spreadsheet can work for a short list. An app is easier to update while you walk the house, attach photos, and search later from a store aisle or a repair visit.",
        ),
        (
            "Does RoomRoster upload my inventory?",
            "No. RoomRoster stores inventory on the Android device. There is no account and no RoomRoster cloud. ZIP export is free if you want your own backup.",
        ),
    ]
    sections = """
          <div class="panel">
            <h2>A practical way to inventory a house</h2>
            <p>Start with one room, not the whole property. Photograph the room, then list the items that would be expensive, hard to replace, or easy to forget: appliances, electronics, tools, furniture, and anything with a serial number. Add model numbers while you can still read the label.</p>
            <p>Give every item a home: kitchen, garage, attic, or a named storage bin. Search only helps if the names are consistent. “HVAC filter 16x25x1” is easier to find later than “filter.”</p>
          </div>
          <div class="grid-3" style="margin-top:16px">
            <article class="card"><h3>Capture</h3><p>Photos, labels, and notes while you are standing in the room. RoomRoster’s on-device OCR can help read appliance and paint labels.</p></article>
            <article class="card"><h3>Organize</h3><p>Rooms and items first. Then paint colors, filters, warranties, receipts, manuals, and bins so the inventory is useful after move-in day.</p></article>
            <article class="card"><h3>Export</h3><p>A home inventory you cannot export is hard to use for insurance, a move, or a new phone. RoomRoster ZIP backup and restore stay free forever.</p></article>
          </div>
          <div class="panel" style="margin-top:16px">
            <h2>How RoomRoster handles home inventory</h2>
            <p>RoomRoster is an offline-first Android home inventory app. The free tier includes 10 items and 3 bins. Pro Lifetime is a one-time $9.99 purchase. Data stays on the device: no account, no cloud, no ads, and no analytics.</p>
            <p>If you are comparing tools, read the <a href="../best-home-inventory-app/">best home inventory app hub</a> and the guides for <a href="../home-inventory-for-insurance/">insurance inventories</a> and <a href="../storage-bin-qr-labels/">storage bin QR labels</a>.</p>
          </div>
    """
    return keyword_page(
        slug="home-inventory-app/",
        title="Home inventory app for Android — RoomRoster",
        description="Build a room-by-room home inventory on Android with RoomRoster. Photos, model numbers, paint, filters, warranties, receipts, and free ZIP export. No account required.",
        eyebrow="Home inventory app",
        h1="A home inventory app you can finish one room at a time",
        lede="RoomRoster is an offline Android home inventory app for rooms, items, photos, and the household records that make the list useful later.",
        sections=sections,
        faq=faq,
        more=[
            ("home-inventory-for-insurance/", "Home inventory for insurance"),
            ("storage-bin-qr-labels/", "Storage bin QR labels"),
            ("warranty-receipt-tracker/", "Warranty and receipt tracker"),
            ("best-home-inventory-app/", "Compare inventory apps"),
        ],
    )


def maintenance() -> str:
    faq = [
        (
            "What belongs in a home maintenance tracker?",
            "Filter sizes and change dates, appliance model numbers, paint colors, warranty windows, manuals, and a note of what you already tried. Those details save a second trip and a guess.",
        ),
        (
            "Is RoomRoster a full home management suite?",
            "RoomRoster is a home records app for inventory and household details. It is not a contractor marketplace, finance dashboard, or cloud project manager.",
        ),
        (
            "Can I use it without creating an account?",
            "Yes. RoomRoster has no account and no cloud. Records stay on the Android device, and ZIP export is free.",
        ),
    ]
    sections = """
          <div class="panel">
            <h2>Home records that prevent repeat work</h2>
            <p>Most maintenance delays are lookup problems. The filter size is on the old filter. The furnace model is on a label behind a panel. The paint color is on a lid in the garage. A home maintenance tracker, or home records app, keeps those facts with the room and the item.</p>
            <p>A useful record includes the item name, location, model, serial, install or purchase date, a photo of the label, the manual if you have it, and the next date that matters — filter change, warranty end, or seasonal service.</p>
          </div>
          <div class="grid-2" style="margin-top:16px">
            <article class="card"><h3>HVAC and filters</h3><p>Save the filter size, the last change, and a photo of the slot. The next hardware-store trip starts with a search, not a tape measure in the aisle.</p></article>
            <article class="card"><h3>Appliances and manuals</h3><p>Keep model and serial with the appliance, plus the receipt and manual. On-device OCR can help read the label when the print is small.</p></article>
            <article class="card"><h3>Paint and finishes</h3><p>A paint color tracker belongs with home records. Brand, color name or code, sheen, and room save a mismatched patch later. See the <a href="../paint-color-tracker/">paint color tracker guide</a>.</p></article>
            <article class="card"><h3>Warranties and receipts</h3><p>A maintenance visit often turns into a warranty question. Keep the receipt with the item. See the <a href="../warranty-receipt-tracker/">warranty and receipt tracker</a>.</p></article>
          </div>
          <div class="panel" style="margin-top:16px">
            <h2>RoomRoster as a home records app</h2>
            <p>RoomRoster, formerly HomeKeeper, is built for this household binder: rooms and items, paint, HVAC filters, appliances, warranties, receipts, manuals, search, and storage bins. It runs offline on Android. Free tier: 10 items and 3 bins. Pro Lifetime: $9.99 once.</p>
          </div>
    """
    return keyword_page(
        slug="home-maintenance-tracker/",
        title="Home maintenance tracker and home records app — RoomRoster",
        description="Track HVAC filters, appliances, paint, warranties, and manuals with RoomRoster, an offline Android home maintenance tracker and home records app.",
        eyebrow="Home maintenance tracker",
        h1="A home maintenance tracker that doubles as a home records app",
        lede="Keep filter sizes, appliance labels, paint colors, manuals, and warranty notes with the rooms they belong to — on the phone, offline.",
        sections=sections,
        faq=faq,
        more=[
            ("paint-color-tracker/", "Paint color tracker"),
            ("warranty-receipt-tracker/", "Warranty and receipt tracker"),
            ("home-inventory-app/", "Home inventory app"),
            ("centriq-alternative/", "Centriq alternative"),
        ],
    )


def paint() -> str:
    faq = [
        (
            "What should I save for each paint color?",
            "Room, surface, brand, color name or code, sheen, date, and a photo of the lid or chip. If a leftover can remains, note where it is stored.",
        ),
        (
            "Can RoomRoster read a paint label?",
            "RoomRoster includes on-device OCR for paint and appliance labels. You can still type or correct any field. Camera images stay on the phone.",
        ),
        (
            "Is paint tracking included in the free tier?",
            "Paint notes are part of RoomRoster’s home records. The free tier includes 10 items and 3 bins. ZIP export stays free.",
        ),
    ]
    sections = """
          <div class="panel">
            <h2>Why paint records disappear</h2>
            <p>Paint fails as a memory, not as a product. The chip gets thrown out, the lid rusts, and the store tint machine is the only remaining copy — if the formula is still on file. A paint color tracker keeps the brand, code, and room together before the next touch-up.</p>
          </div>
          <div class="grid-3" style="margin-top:16px">
            <article class="card"><h3>One record per surface</h3><p>Walls, trim, doors, cabinets, and ceilings often use different sheens. Save them separately so a gallon of eggshell does not get used on satin trim.</p></article>
            <article class="card"><h3>Photograph the lid</h3><p>A photo of the label beats a typed guess. RoomRoster can use on-device OCR to help read the label, then you confirm the fields.</p></article>
            <article class="card"><h3>Tie leftovers to a bin</h3><p>If leftover paint lives in the garage, put it in a labeled storage bin and note the bin on the paint record. Scan the QR label later instead of opening every can.</p></article>
          </div>
          <div class="panel" style="margin-top:16px">
            <h2>Paint tracking in RoomRoster</h2>
            <p>RoomRoster stores paint colors with the rest of the house binder: rooms, items, filters, warranties, and receipts. It is offline-first on Android, with no account and no cloud. Pair this page with the <a href="../home-maintenance-tracker/">home maintenance tracker</a> and <a href="../storage-bin-qr-labels/">storage bin QR labels</a>.</p>
          </div>
    """
    return keyword_page(
        slug="paint-color-tracker/",
        title="Paint color tracker app for Android — RoomRoster",
        description="Save paint brand, color code, sheen, and room with RoomRoster’s paint color tracker. On-device OCR, offline Android storage, and free ZIP export.",
        eyebrow="Paint color tracker",
        h1="A paint color tracker for the next touch-up, not a guess",
        lede="Record brand, color, sheen, and room while the lid is still readable. RoomRoster keeps paint notes with the rest of your home records on Android.",
        sections=sections,
        faq=faq,
        more=[
            ("home-maintenance-tracker/", "Home maintenance tracker"),
            ("storage-bin-qr-labels/", "Storage bin QR labels"),
            ("home-inventory-app/", "Home inventory app"),
        ],
    )


def bins() -> str:
    faq = [
        (
            "How do QR labels help with storage bins?",
            "A printed QR label lets you scan the bin and see what you packed, instead of opening unlabeled totes in an attic or garage.",
        ),
        (
            "How many bins are free in RoomRoster?",
            "The free tier includes 3 storage bins and 10 items. ZIP export stays free. Pro Lifetime is a one-time $9.99 purchase.",
        ),
        (
            "Does scanning upload photos?",
            "No. RoomRoster uses the camera on-device to scan bin QR codes. Photos used for scanning are processed on the phone.",
        ),
    ]
    sections = """
          <div class="panel">
            <h2>A bin system that still works next December</h2>
            <p>Storage fails when the label says “misc.” A storage bin QR label organizer works if each bin has a stable name, a short contents list, a photo, and a printed code you can scan later. Pack by season or by room, not by whatever fit in the tote that afternoon.</p>
            <ol>
              <li>Name the bin for a person who did not pack it: “Holiday lights — porch” beats “Bin 4.”</li>
              <li>List the contents that matter, plus a photo of the open bin.</li>
              <li>Print the QR label and put it on a short side, not only the lid that gets stacked over.</li>
              <li>Scan before you buy duplicates of lights, filters, or camping gear.</li>
            </ol>
          </div>
          <div class="grid-2" style="margin-top:16px">
            <article class="card"><h3>What RoomRoster stores</h3><p>Storage bins with printable QR labels, plus the rooms and items around them. Search finds a bin or an item without a cloud account.</p></article>
            <article class="card"><h3>Keep a backup</h3><p>Export a ZIP after a big packing weekend. Restore stays free. You choose where the file goes.</p></article>
          </div>
    """
    return keyword_page(
        slug="storage-bin-qr-labels/",
        title="Storage bin QR label organizer — RoomRoster",
        description="Organize attic and garage storage with RoomRoster: named bins, printable QR labels, on-device scanning, and free ZIP backup on Android.",
        eyebrow="Storage bin QR labels",
        h1="A storage bin QR label organizer for attics, garages, and closets",
        lede="Name the bin, list what went in, print a QR label, and scan it later. RoomRoster keeps the bin list on your Android phone.",
        sections=sections,
        faq=faq,
        more=[
            ("home-inventory-app/", "Home inventory app"),
            ("paint-color-tracker/", "Paint color tracker"),
            ("home-inventory-for-insurance/", "Home inventory for insurance"),
        ],
    )


def warranty() -> str:
    faq = [
        (
            "What should a warranty record include?",
            "Item, purchase date, store, warranty length or end date, receipt photo, model, serial, and the manual if you have it.",
        ),
        (
            "Can I attach PDFs?",
            "RoomRoster stores photos and PDFs with household records on the device, including receipts and manuals.",
        ),
        (
            "Is export free?",
            "Yes. ZIP backup and export stay free forever, including on the free tier.",
        ),
    ]
    sections = """
          <div class="panel">
            <h2>Receipts are only useful if you can find them</h2>
            <p>A warranty and receipt tracker is a filing habit. Photograph the receipt the day you buy the appliance. Save the model and serial from the label. Note the warranty end date. Put the PDF manual with the same item so a repair visit does not start in three different apps.</p>
            <p>Paper fades and email receipts get buried. A single item record — fridge, washer, mower, TV — should answer: when did we buy it, where is the receipt, is it still under warranty, and where is the manual?</p>
          </div>
          <div class="grid-3" style="margin-top:16px">
            <article class="card"><h3>At purchase</h3><p>Photo the receipt and the label. Enter the store and date while you still remember them.</p></article>
            <article class="card"><h3>At install</h3><p>Add the room, installer notes, and filter or part sizes that belong with the appliance.</p></article>
            <article class="card"><h3>At claim time</h3><p>Search the item, open the receipt and warranty, and export a ZIP if you need a copy off the phone.</p></article>
          </div>
          <div class="panel" style="margin-top:16px">
            <h2>RoomRoster for warranties and receipts</h2>
            <p>RoomRoster keeps warranties, receipts, and manuals with rooms and items. On-device OCR can help read the appliance label. Data stays on the Android device. See also the <a href="../home-inventory-for-insurance/">insurance inventory guide</a>.</p>
          </div>
    """
    return keyword_page(
        slug="warranty-receipt-tracker/",
        title="Warranty and receipt tracker for home appliances — RoomRoster",
        description="Keep appliance warranties, receipts, manuals, model numbers, and serials with RoomRoster, an offline Android warranty and receipt tracker.",
        eyebrow="Warranty and receipt tracker",
        h1="A warranty and receipt tracker that stays with the appliance",
        lede="Save the receipt, model, serial, manual, and warranty date on the same item record. RoomRoster keeps that file on your phone.",
        sections=sections,
        faq=faq,
        more=[
            ("home-maintenance-tracker/", "Home maintenance tracker"),
            ("home-inventory-for-insurance/", "Home inventory for insurance"),
            ("home-inventory-app/", "Home inventory app"),
        ],
    )


def insurance() -> str:
    faq = [
        (
            "Does a home inventory replace an insurance policy?",
            "No. An inventory is a record of belongings and household details. Coverage questions belong with your insurer or agent. A clear list with photos and receipts can make a claim conversation more concrete.",
        ),
        (
            "What should I photograph first?",
            "High-value items, electronics, tools, jewelry, appliances, and anything with a serial number. Then walk room by room so ordinary belongings are not missing from the list.",
        ),
        (
            "Can I export the inventory?",
            "Yes. RoomRoster ZIP export and restore stay free forever. You choose where the backup file goes. RoomRoster does not keep a copy on a RoomRoster server.",
        ),
    ]
    sections = """
          <div class="panel">
            <h2>Build the inventory before you need it</h2>
            <p>A home inventory for insurance is a dated record of what you own, where it lives, and what proof you have. After a loss, memory is a poor catalog. Photos, serial numbers, and receipts are better. This page is practical record-keeping, not insurance advice.</p>
            <p>Work room by room. Open drawers and closets. Photograph groups of items, then add details for anything valuable. Store receipts and manuals with the item. If belongings live in bins, label the bins and list the contents.</p>
          </div>
          <div class="grid-2" style="margin-top:16px">
            <article class="card"><h3>Useful fields</h3><p>Item name, room, photo, brand, model, serial, purchase date, price if known, receipt, and notes about condition.</p></article>
            <article class="card"><h3>Keep a copy off the phone</h3><p>Export a ZIP and store it somewhere you control. If the phone is lost with the house, the inventory should still exist.</p></article>
          </div>
          <div class="panel" style="margin-top:16px">
            <h2>How RoomRoster helps</h2>
            <p>RoomRoster is an offline Android home inventory app: rooms, items, photos, search, warranties, receipts, manuals, and storage bins with QR labels. There is no account and no cloud. Free tier: 10 items and 3 bins. Pro Lifetime: $9.99 once. Compare other tools on the <a href="../best-home-inventory-app/">best home inventory app</a> page.</p>
          </div>
    """
    return keyword_page(
        slug="home-inventory-for-insurance/",
        title="Home inventory for insurance — RoomRoster Android app",
        description="Create a room-by-room home inventory for insurance records with photos, serials, receipts, and free ZIP export. RoomRoster keeps the list on your Android phone.",
        eyebrow="Home inventory for insurance",
        h1="A home inventory for insurance records, built before a claim",
        lede="Photograph rooms, save serials and receipts, and export a ZIP you control. RoomRoster is an offline Android home inventory app for that household record.",
        sections=sections,
        faq=faq,
        more=[
            ("home-inventory-app/", "Home inventory app"),
            ("warranty-receipt-tracker/", "Warranty and receipt tracker"),
            ("storage-bin-qr-labels/", "Storage bin QR labels"),
            ("best-home-inventory-app/", "Compare inventory apps"),
        ],
    )


PAGES = [
    ("", 1.0),
    ("privacy/", 0.6),
    ("best-home-inventory-app/", 0.9),
    ("sortly-alternative/", 0.8),
    ("encircle-alternative/", 0.8),
    ("homezada-alternative/", 0.8),
    ("nest-egg-alternative/", 0.8),
    ("centriq-alternative/", 0.8),
    ("home-inventory-app/", 0.9),
    ("home-maintenance-tracker/", 0.8),
    ("paint-color-tracker/", 0.8),
    ("storage-bin-qr-labels/", 0.8),
    ("warranty-receipt-tracker/", 0.8),
    ("home-inventory-for-insurance/", 0.8),
]


def sitemap() -> str:
    urls = []
    for path, priority in PAGES:
        loc = BASE + path
        urls.append(
            f"  <url><loc>{loc}</loc><lastmod>2026-12-29</lastmod><changefreq>monthly</changefreq><priority>{priority:.1f}</priority></url>"
        )
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(urls)
        + "\n</urlset>\n"
    )


def main() -> None:
    write("index.html", landing())
    write("privacy/index.html", privacy_page())
    write("best-home-inventory-app/index.html", hub())
    write("sortly-alternative/index.html", sortly())
    write("encircle-alternative/index.html", encircle())
    write("homezada-alternative/index.html", homezada())
    write("nest-egg-alternative/index.html", nestegg())
    write("centriq-alternative/index.html", centriq())
    write("home-inventory-app/index.html", home_inventory())
    write("home-maintenance-tracker/index.html", maintenance())
    write("paint-color-tracker/index.html", paint())
    write("storage-bin-qr-labels/index.html", bins())
    write("warranty-receipt-tracker/index.html", warranty())
    write("home-inventory-for-insurance/index.html", insurance())
    (ROOT / "sitemap.xml").write_text(sitemap(), encoding="utf-8")
    print("built", len(PAGES), "pages")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""One-off generator for the Trackzio website guide PDF."""

from reportlab.lib.colors import Color, white
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    PageBreak,
    KeepTogether,
    ListFlowable,
    ListItem,
    HRFlowable,
)

OUT = "/Users/jayakrishnacheemala/trackzio apps/trackzio-website/Trackzio-Website-Guide.pdf"

INK = Color(0.11, 0.10, 0.09)
GREEN = Color(0.12, 0.30, 0.23)
GREEN_SOFT = Color(0.93, 0.96, 0.94)
MUTED = Color(0.34, 0.32, 0.30)
RULE = Color(0.86, 0.84, 0.82)
HEAD_BG = Color(0.12, 0.30, 0.23)
ROW_ALT = Color(0.97, 0.96, 0.95)


def styles():
    base = getSampleStyleSheet()
    s = {}
    s["cover_kicker"] = ParagraphStyle(
        "cover_kicker",
        fontName="Helvetica",
        fontSize=10,
        leading=14,
        textColor=GREEN,
        tracking=1.2,
        spaceAfter=8,
    )
    s["cover_title"] = ParagraphStyle(
        "cover_title",
        fontName="Helvetica-Bold",
        fontSize=26,
        leading=31,
        textColor=INK,
        spaceAfter=10,
    )
    s["cover_sub"] = ParagraphStyle(
        "cover_sub",
        fontName="Helvetica",
        fontSize=12,
        leading=17,
        textColor=MUTED,
        spaceAfter=6,
    )
    s["h1"] = ParagraphStyle(
        "h1",
        fontName="Helvetica-Bold",
        fontSize=16,
        leading=20,
        textColor=GREEN,
        spaceBefore=14,
        spaceAfter=6,
        keepWithNext=True,
    )
    s["h2"] = ParagraphStyle(
        "h2",
        fontName="Helvetica-Bold",
        fontSize=12,
        leading=16,
        textColor=INK,
        spaceBefore=10,
        spaceAfter=4,
        keepWithNext=True,
    )
    s["body"] = ParagraphStyle(
        "body",
        fontName="Helvetica",
        fontSize=10,
        leading=14,
        textColor=INK,
        spaceAfter=6,
        alignment=TA_LEFT,
    )
    s["small"] = ParagraphStyle(
        "small",
        fontName="Helvetica",
        fontSize=8.5,
        leading=11.5,
        textColor=INK,
    )
    s["th"] = ParagraphStyle(
        "th",
        fontName="Helvetica-Bold",
        fontSize=8,
        leading=10.5,
        textColor=white,
    )
    s["td"] = ParagraphStyle(
        "td",
        fontName="Helvetica",
        fontSize=8,
        leading=10.5,
        textColor=INK,
    )
    s["tdcode"] = ParagraphStyle(
        "tdcode",
        fontName="Courier",
        fontSize=7.5,
        leading=10,
        textColor=INK,
    )
    s["bullet"] = ParagraphStyle(
        "bullet",
        fontName="Helvetica",
        fontSize=10,
        leading=13.5,
        textColor=INK,
        leftIndent=0,
    )
    s["footer"] = ParagraphStyle(
        "footer",
        fontName="Helvetica",
        fontSize=8,
        textColor=MUTED,
    )
    s["callout"] = ParagraphStyle(
        "callout",
        fontName="Helvetica",
        fontSize=10,
        leading=14,
        textColor=INK,
    )
    return s


S = styles()


def P(text, style="body"):
    return Paragraph(text, S[style])


def bullets(items):
    block = []
    for item in items:
        block.append(Paragraph("-  " + item, S["bullet"]))
    block.append(Spacer(1, 4))
    return KeepTogether(block)


def table(headers, rows, col_widths):
    head = [Paragraph(h, S["th"]) for h in headers]
    body = []
    for row in rows:
        body.append([Paragraph(str(cell), S["td"]) for cell in row])
    data = [head] + body
    t = Table(data, colWidths=col_widths, repeatRows=1)
    style_cmds = [
        ("BACKGROUND", (0, 0), (-1, 0), HEAD_BG),
        ("TEXTCOLOR", (0, 0), (-1, 0), white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("GRID", (0, 0), (-1, -1), 0.3, RULE),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [white, ROW_ALT]),
    ]
    t.setStyle(TableStyle(style_cmds))
    return t


def callout(text):
    inner = Paragraph(text, S["callout"])
    t = Table([[inner]], colWidths=[7.1 * inch])
    t.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), GREEN_SOFT),
                ("LEFTPADDING", (0, 0), (-1, -1), 10),
                ("RIGHTPADDING", (0, 0), (-1, -1), 10),
                ("TOPPADDING", (0, 0), (-1, -1), 8),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
                ("LINEBEFORE", (0, 0), (0, -1), 3, GREEN),
            ]
        )
    )
    return t


def header_footer(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(GREEN)
    canvas.rect(0, letter[1] - 28, letter[0], 28, fill=1, stroke=0)
    canvas.setFillColor(white)
    canvas.setFont("Helvetica", 8)
    canvas.drawString(0.7 * inch, letter[1] - 18, "Trackzio website guide")
    canvas.drawRightString(letter[0] - 0.7 * inch, letter[1] - 18, "Internal")
    canvas.setFillColor(MUTED)
    canvas.setFont("Helvetica", 8)
    canvas.drawString(0.7 * inch, 0.4 * inch, "trackzio-website")
    canvas.drawRightString(letter[0] - 0.7 * inch, 0.4 * inch, f"Page {doc.page}")
    canvas.setStrokeColor(RULE)
    canvas.line(0.7 * inch, 0.55 * inch, letter[0] - 0.7 * inch, 0.55 * inch)
    canvas.restoreState()


def build():
    doc = SimpleDocTemplate(
        OUT,
        pagesize=letter,
        leftMargin=0.7 * inch,
        rightMargin=0.7 * inch,
        topMargin=0.62 * inch,
        bottomMargin=0.7 * inch,
        title="Trackzio website guide",
        author="Trackzio",
    )
    story = []
    W = 7.1 * inch

    story.append(Spacer(1, 8))
    story.append(P("TRACKZIO.COM", "cover_kicker"))
    story.append(P("How this website works", "cover_title"))
    story.append(
        P(
            "A plain guide to the screens, the files you edit, how to add or remove something, and every form and API the site actually calls.",
            "cover_sub",
        )
    )
    story.append(Spacer(1, 6))
    story.append(HRFlowable(width="100%", thickness=1, color=GREEN, spaceAfter=10))

    story.append(P("1. The short version", "h1"))
    story.append(
        P(
            "This site is the public website for Trackzio, the company behind Coinzy, Banknote, Insecto, Habiteazy, Rockzy, Plantzy, Antiqzy, and Shroomzy. It is a marketing site. There is no login, no admin panel, and no database."
        )
    )
    story.append(
        P(
            "Pages are React components. The words and lists that change often (apps, blog posts, team, jobs) live in files under the <font face='Courier' size='9'>content/</font> folder. Next.js reads those files when the site is built and turns them into HTML."
        )
    )
    story.append(
        callout(
            "<b>To change something:</b> find the file in the tables below, edit it, run <font face='Courier' size='9'>npm run validate</font>, then rebuild and deploy. Visitors do not see the change until the new build is live."
        )
    )

    story.append(P("2. Yes, it is component based", "h1"))
    story.append(
        P(
            "The UI is React. A page is a small route file that loads data and renders a screen. The screen is made of smaller components. Shared chrome (header, footer, toasts) wraps every page."
        )
    )
    story.append(
        table(
            ["Layer", "Where it lives", "What it does"],
            [
                ["Route", "pages/*.tsx or app/**/page.tsx", "URL. Loads data. Renders one screen."],
                ["Screen", "src/screens/*.tsx", "The actual page layout and copy."],
                ["Component", "src/components/*.tsx", "Pieces reused across screens."],
                ["UI kit", "src/components/ui/*", "Buttons, inputs, dialogs (shadcn / Radix)."],
                ["Content loader", "src/lib/content/*", "Reads JSON and Markdown, checks the shape with Zod."],
                ["Styles", "src/index.css, tailwind.config.ts", "Colors, type, spacing. Tailwind classes in the JSX."],
            ],
            [1.25 * inch, 2.55 * inch, 3.3 * inch],
        )
    )
    story.append(Spacer(1, 6))
    story.append(P("Shared pieces you will touch often", "h2"))
    story.append(
        bullets(
            [
                "<b>Header</b> - <font face='Courier' size='9'>src/components/Header.tsx</font>. Nav links, the Our Apps menu, the Explore Apps button.",
                "<b>Footer</b> - <font face='Courier' size='9'>src/components/Footer.tsx</font>. Social links, Get in Touch, Become a partner, per-app privacy and terms links.",
                "<b>Layout</b> - <font face='Courier' size='9'>src/components/Layout.tsx</font>. Puts header, page, and footer together.",
                "<b>App showcase</b> - <font face='Courier' size='9'>src/components/FloatingAppShowcase.tsx</font>. The product grid on the home page.",
                "<b>Partner form</b> - <font face='Courier' size='9'>src/components/PartnerForm.tsx</font>. The application form on /partners.",
            ]
        )
    )
    story.append(
        P(
            "Styling uses Tailwind class names on the components, plus a few global classes in <font face='Courier' size='9'>src/index.css</font>. There is no separate CSS file per page."
        )
    )

    story.append(P("3. Two routers, one site", "h1"))
    story.append(
        P(
            "Next.js is running both of its routers in this repo. That is normal for a site that grew over time. Both sides use the same screens and the same header and footer."
        )
    )
    story.append(
        table(
            ["Router", "Folder", "Pages"],
            [
                ["Pages Router", "pages/", "Home, About, Partners, Careers, Help, company legal, per-app legal, two API routes."],
                ["App Router", "app/", "App detail (/apps/coinzy and the rest), Blog, account deletion, sitemap."],
            ],
            [1.3 * inch, 1.1 * inch, 4.7 * inch],
        )
    )
    story.append(Spacer(1, 6))
    story.append(
        P(
            "The root <font face='Courier' size='9'>README.md</font> still says the project is Vite. Ignore that. <font face='Courier' size='9'>package.json</font> runs <font face='Courier' size='9'>next dev</font> and <font face='Courier' size='9'>next build</font>."
        )
    )

    story.append(P("4. Every screen", "h1"))
    story.append(
        P(
            "Open the route file if you only need the URL or SEO title. Open the screen file if you need to change layout or hardcoded sentences."
        )
    )
    story.append(
        table(
            ["URL", "What the visitor sees", "Open this file"],
            [
                ["/", "Hero, app grid, company numbers, reviews.", "pages/index.tsx then src/screens/Index.tsx"],
                ["/about", "Company story and team photos.", "pages/about.tsx then src/screens/About.tsx"],
                ["/partners", "Partner pitch, steps, FAQs, application form.", "pages/partners.tsx then src/screens/Partners.tsx"],
                ["/blog", "List of posts, newest first.", "app/blog/page.tsx then src/screens/Blog.tsx"],
                ["/blog/{slug}", "One article.", "app/blog/[slug]/page.tsx then src/screens/BlogArticle.tsx"],
                ["/apps/{id}", "One app: description, stores, features, screenshots, reviews, FAQs.", "app/apps/[appId]/page.tsx then src/screens/AppDetail.tsx"],
                ["/careers", "Culture and open roles. Apply opens a Google Form.", "pages/careers.tsx then src/screens/Careers.tsx"],
                ["/help", "FAQs and a form that opens the visitor's email app.", "pages/help.tsx then src/screens/Help.tsx"],
                ["/privacy", "Company privacy policy.", "pages/privacy.tsx then src/screens/Privacy.tsx"],
                ["/trackzio-terms", "Company terms. /terms redirects here.", "pages/trackzio-terms.tsx then src/screens/TrackzioTerms.tsx"],
                ["/account-deletion", "Request to delete an app account. Not indexed by Google.", "app/account-deletion/page.tsx then src/screens/AccountDataDeletion.tsx"],
                ["Store legal URLs", "Each app's privacy and terms, at the exact URL the app stores already use.", "See section 8."],
            ],
            [1.35 * inch, 2.85 * inch, 2.9 * inch],
        )
    )
    story.append(Spacer(1, 6))
    story.append(P("Home page, section by section", "h2"))
    story.append(
        bullets(
            [
                "<b>Hero</b> - headline and Discover Our Story. Copy is in <font face='Courier' size='8'>src/screens/Index.tsx</font>.",
                "<b>Our products</b> - section id is <font face='Courier' size='8'>apps</font>. The header button Explore Apps scrolls here. The component is FloatingAppShowcase. The cards come from published apps.",
                "<b>Numbers</b> - downloads, rating, active users. Values are in <font face='Courier' size='8'>src/lib/companyMetrics.ts</font>. Home and Partners both read that file.",
                "<b>Reviews</b> - quotes from <font face='Courier' size='8'>content/apps/app-details.json</font>, filterable by app.",
            ]
        )
    )
    story.append(
        P(
            "<font face='Courier' size='9'>/apps</font> does not have its own page. <font face='Courier' size='9'>next.config.mjs</font> redirects it to <font face='Courier' size='9'>/#apps</font>. <font face='Courier' size='9'>src/screens/Apps.tsx</font> and <font face='Courier' size='9'>src/screens/Contact.tsx</font> are leftover screens. Nothing routes to them. Help is the contact page."
        )
    )

    story.append(P("5. Where content lives", "h1"))
    story.append(
        table(
            ["You want to change", "File", "Notes"],
            [
                ["Which apps show, and in what order", "content/apps/apps.json", "published true/false and order."],
                ["App name, description, store links, features, screenshot names", "Same apps.json row", "id and slug must match, kebab-case."],
                ["App reviews, FAQs, review screenshots", "content/apps/app-details.json", "Keyed by app id. Empty is ok."],
                ["Logo and screenshot image files", "src/assets/ and src/lib/content/appAssets.ts", "The JSON names the file. The map imports it."],
                ["Blog post", "content/blogs/{slug}.md", "Filename must equal the slug in the header."],
                ["Team member", "content/team/team.json", "Photo goes in public/content/team/."],
                ["Job listing", "content/jobs/jobs.json", "applyUrl is the Google Form."],
                ["Company-wide numbers", "src/lib/companyMetrics.ts", "Not JSON."],
                ["Partner page FAQs and steps", "src/lib/partnerForm.ts", "PARTNER_FAQS, PARTNER_STEPS, PARTNER_WAYS."],
                ["Help FAQs", "src/screens/Help.tsx", "The faqs array near the top."],
                ["About story paragraphs", "src/screens/About.tsx", "journeyBlocks array. Team photos are JSON."],
                ["Nav labels", "src/components/Header.tsx", "navItems array."],
                ["App privacy / terms text", "content/apps/legal/{id}/privacy.md and terms.md", "Public URL is separate. See section 8."],
            ],
            [2.15 * inch, 2.45 * inch, 2.5 * inch],
        )
    )
    story.append(Spacer(1, 8))
    story.append(
        callout(
            "Slugs must be lowercase with hyphens only, and unique across blogs, apps, team, and jobs. Run <font face='Courier' size='9'>npm run validate</font> before a pull request. The rules are also written in <font face='Courier' size='9'>content/README.md</font>."
        )
    )

    story.append(P("6. Add, edit, hide, or delete", "h1"))
    story.append(P("Blog post", "h2"))
    story.append(
        bullets(
            [
                "<b>Add:</b> create <font face='Courier' size='8'>content/blogs/my-new-post.md</font>. Put title, slug, published, date, dateDisplay, category, excerpt, readTime, image, and author in the YAML block at the top. The slug must equal the filename. Put the image under <font face='Courier' size='8'>public/</font> and point image at that path, for example <font face='Courier' size='8'>/assets/blog/photo.jpg</font>.",
                "<b>Edit:</b> change that same markdown file. The body under the YAML is the article.",
                "<b>Hide:</b> set published to false. The post stays in git but leaves the site.",
                "<b>Delete:</b> delete the markdown file (and the image if nothing else uses it).",
                "One post can be marked blogOfTheWeek: true. The listing uses that as the featured post.",
            ]
        )
    )
    story.append(P("Job", "h2"))
    story.append(
        bullets(
            [
                "<b>Add:</b> add an object to <font face='Courier' size='8'>content/jobs/jobs.json</font> with slug, title, description, location, type, applyUrl, order, published.",
                "<b>Edit:</b> change those fields. order controls the list order and must be unique.",
                "<b>Hide:</b> published false. <b>Delete:</b> remove the object.",
                "Apply does not post to this website. It opens the Google Form in applyUrl.",
            ]
        )
    )
    story.append(P("Team member", "h2"))
    story.append(
        bullets(
            [
                "<b>Add:</b> put the photo at <font face='Courier' size='8'>public/content/team/jane-doe.jpg</font> and add a row to <font face='Courier' size='8'>content/team/team.json</font> with slug, name, role, linkedin, image, published. The image value is the URL path, starting with /.",
                "<b>Hide:</b> published false. <b>Delete:</b> remove the row and the photo.",
            ]
        )
    )
    story.append(P("Company numbers, nav, footer, hardcoded page copy", "h2"))
    story.append(
        bullets(
            [
                "Numbers: edit <font face='Courier' size='8'>src/lib/companyMetrics.ts</font>.",
                "Menu: edit navItems in <font face='Courier' size='8'>src/components/Header.tsx</font>.",
                "Footer buttons and social links: <font face='Courier' size='8'>src/components/Footer.tsx</font>. Coinzy pages swap in Coinzy social links.",
                "Home hero, About story, Careers culture blurbs, Help FAQs: edit the screen file named in section 4. Those sentences are not in content/.",
            ]
        )
    )

    story.append(P("7. Adding or changing an app", "h1"))
    story.append(
        P(
            "An app is the one thing that is more than a single file. The JSON says what to show. Code imports the pictures. Legal pages are markdown plus a public URL."
        )
    )
    story.append(P("To add an app", "h2"))
    story.append(
        bullets(
            [
                "1. Add a row to <font face='Courier' size='8'>content/apps/apps.json</font>. id and slug are the same kebab-case word. That word is the URL: /apps/{id}. Set published true and an order number.",
                "2. Fill name, fullName, tagline, longDescription, accentHsl, iosUrl, androidUrl (use null if that store does not exist), stats, features, optional featureCaptions, and the screenshot filenames.",
                "3. Drop the logo and screenshots into <font face='Courier' size='8'>src/assets/</font> (screenshots go in <font face='Courier' size='8'>src/assets/screenshots/</font>).",
                "4. Import those files and add them to the maps in <font face='Courier' size='8'>src/lib/content/appAssets.ts</font>. The JSON logo and screenshot strings must match the map keys.",
                "5. Optional: add reviews and FAQs under that id in <font face='Courier' size='8'>content/apps/app-details.json</font>.",
                "6. Add <font face='Courier' size='8'>content/apps/legal/{id}/privacy.md</font> and <font face='Courier' size='8'>terms.md</font>.",
                "7. Register the public store URLs in <font face='Courier' size='8'>src/lib/appStoreLegalUrls.ts</font> and the matching rewrite and redirect in <font face='Courier' size='8'>next.config.mjs</font>. Copy an existing app and change the paths.",
                "8. Run <font face='Courier' size='8'>npm run validate</font>, then <font face='Courier' size='8'>npm run build</font>. App pages are generated at build time. A new id will not exist until the next build.",
            ]
        )
    )
    story.append(P("To edit an app", "h2"))
    story.append(
        bullets(
            [
                "Wording, links, features, stats: the row in apps.json.",
                "Reviews and FAQs: app-details.json.",
                "A new screenshot: add the file, add the import in appAssets.ts, add the filename to the screenshots array.",
                "SEO title and description: seoTitle and seoDescription on the apps.json row. If those are missing, the app page builds them from fullName and the description.",
            ]
        )
    )
    story.append(P("To hide or remove an app", "h2"))
    story.append(
        bullets(
            [
                "<b>Hide from the site:</b> set published to false. It leaves the home grid, the header menu, and /apps/{id}.",
                "<b>Old URLs:</b> banknote-ai and habit-eazy already redirect to banknotes and habiteazy in next.config.mjs. Add a redirect there if you rename an id.",
                "Do not delete the legal markdown if the app stores still link to the privacy or terms URL.",
            ]
        )
    )

    story.append(P("8. Legal pages and old URLs", "h1"))
    story.append(
        P(
            "App stores already point at specific URLs such as /privacy-policy-coinzy and /coinzy-terms. Those strings must stay. The real page files live at paths like pages/coinzy/privacy-policy.tsx. Next rewrites the store URL onto that file, then redirects the nested path back to the store URL so bookmarks stay stable."
        )
    )
    story.append(
        bullets(
            [
                "Look up the public path in <font face='Courier' size='8'>src/lib/appStoreLegalUrls.ts</font>.",
                "Look up the rewrite and redirect pairs in <font face='Courier' size='8'>next.config.mjs</font>.",
                "The words on the page come from <font face='Courier' size='8'>content/apps/legal/{folder}/privacy.md</font> or terms.md. Some folders use a store-style name (banknotes, habiteazy, insecto) that is not the same as the public URL segment.",
                "A catch-all also exists: <font face='Courier' size='8'>pages/[appId]/privacy-policy.tsx</font> and <font face='Courier' size='8'>pages/[appId]/terms.tsx</font>.",
                "Company policy is not markdown. Edit <font face='Courier' size='8'>src/screens/Privacy.tsx</font> and <font face='Courier' size='8'>src/screens/TrackzioTerms.tsx</font>.",
                "<font face='Courier' size='8'>/privacy-policy</font> redirects to <font face='Courier' size='8'>/privacy</font>. <font face='Courier' size='8'>/terms</font> redirects to <font face='Courier' size='8'>/trackzio-terms</font>.",
            ]
        )
    )

    story.append(P("9. APIs and outside services", "h1"))
    story.append(
        P(
            "Most pages never call an API. They are HTML built from files. These are the only network calls."
        )
    )
    story.append(
        table(
            ["Call", "Who calls it", "What it does"],
            [
                [
                    "POST partner Lambda URL",
                    "PartnerForm.tsx on /partners",
                    "Env var NEXT_PUBLIC_PARTNER_APPLICATION_ENDPOINT. In production this is lambda/partner-application/index.js, which appends a row to Google Sheets.",
                ],
                [
                    "POST /api/partner-application",
                    "Not used by the form today",
                    "A second saver in pages/api/partner-application.ts. It validates, rate-limits, and posts to a Google Apps Script webhook (GOOGLE_SHEETS_WEBHOOK_URL). The live form does not call this route. It calls the Lambda URL above.",
                ],
                [
                    "GET /api/visitor-country",
                    "PartnerForm, on load",
                    "Reads country, city, and region from hosting headers (Vercel, Cloudflare, and similar) so the form can prefill location. middleware.ts copies geo onto those headers.",
                ],
                [
                    "GET https://api.bigdatacloud.net/data/reverse-geocode-client",
                    "PartnerForm, only if the browser shares location and the header lookup had no city",
                    "Turns latitude and longitude into city and region. No API key in the code.",
                ],
                [
                    "POST NEXT_PUBLIC_ACCOUNT_DELETION_ENDPOINT",
                    "AccountDataDeletion.tsx",
                    "Sends name, email, app, reason, consent, and the reCAPTCHA token. The endpoint itself is not in this repo.",
                ],
                [
                    "Google reCAPTCHA",
                    "Account deletion page",
                    "Shown when NEXT_PUBLIC_RECAPTCHA_SITE_KEY is set. The token is sent as recaptchaToken and recaptchaResponse.",
                ],
                [
                    "mailto:developer@trackzio.com",
                    "Help page form",
                    "Not an API. The browser opens an email with the message filled in.",
                ],
                [
                    "Google Forms",
                    "Careers Apply buttons and the footer feedback button",
                    "External links. The forms are not in this repo.",
                ],
                [
                    "gtag, if present on the page",
                    "src/lib/analytics.ts",
                    "Click and page events. If gtag is missing, events stay in a small in-memory list and are not sent anywhere.",
                ],
            ],
            [1.85 * inch, 1.7 * inch, 3.55 * inch],
        )
    )
    story.append(Spacer(1, 8))
    story.append(P("Environment variables that matter", "h2"))
    story.append(
        bullets(
            [
                "<b>NEXT_PUBLIC_PARTNER_APPLICATION_ENDPOINT</b> - public Lambda URL. Without it, the partner form shows a send-failed message and does not submit.",
                "<b>GOOGLE_SERVICE_ACCOUNT_JSON</b> - set on the Lambda, not in the Next app. The service account must be able to edit the partner spreadsheet.",
                "<b>GOOGLE_SHEETS_WEBHOOK_URL</b> and <b>GOOGLE_SHEETS_WEBHOOK_SECRET</b> - used only by pages/api/partner-application.ts and scripts/PartnerApplications.gs.",
                "<b>NEXT_PUBLIC_ACCOUNT_DELETION_ENDPOINT</b> - where deletion requests are posted.",
                "<b>NEXT_PUBLIC_RECAPTCHA_SITE_KEY</b> - account deletion captcha. If it is empty, the page skips captcha.",
            ]
        )
    )

    story.append(P("10. Flows, step by step", "h1"))

    story.append(P("Opening any normal page", "h2"))
    story.append(
        bullets(
            [
                "1. The browser asks Next.js for a URL.",
                "2. middleware.ts checks the path. A few old legal aliases redirect. /api/visitor-country gets geo headers attached.",
                "3. next.config.mjs may rewrite or redirect (store legal URLs, /apps to /#apps, old app ids).",
                "4. The route file runs. For blogs, apps, team, and jobs it reads content/ through src/lib/content/.",
                "5. The screen component renders. Layout adds the header and footer.",
                "6. In the browser, analytics records a page view if that screen calls usePageAnalytics.",
            ]
        )
    )

    story.append(P("Partner application", "h2"))
    story.append(
        bullets(
            [
                "1. Visitor opens /partners. pages/partners.tsx renders Partners, which renders PartnerForm.",
                "2. The form asks /api/visitor-country and fills country, city, and region when it can. If that has no city, it may ask the browser for location and call BigDataCloud.",
                "3. The visitor fills the form. A hidden fax field is a spam trap. If it is filled, the form pretends success and does not send.",
                "4. Submit runs validatePartnerApplication in src/lib/partnerForm.ts in the browser first.",
                "5. The browser POSTs JSON to NEXT_PUBLIC_PARTNER_APPLICATION_ENDPOINT.",
                "6. lambda/partner-application/index.js checks the fields and appends one row to the Partner applications tab. Status starts as New.",
                "7. The form shows a thank-you state with the person's first name.",
            ]
        )
    )
    story.append(
        P(
            "The Next API route pages/api/partner-application.ts is a parallel path: same kind of check, plus a 5-per-hour limit per IP and a minimum fill time, then a webhook into Google Apps Script. The React form does not call it. If you change validation, change both src/lib/partnerForm.ts and the Lambda, or the browser and the server will disagree."
        )
    )

    story.append(P("Help / contact", "h2"))
    story.append(
        bullets(
            [
                "1. Visitor opens /help.",
                "2. FAQs are the array in src/screens/Help.tsx. Editing them is a code change.",
                "3. The form checks name, email, and message length in the browser.",
                "4. Submit builds a mailto link to developer@trackzio.com and opens it. Nothing is stored on the server.",
                "5. The feedback button in the footer opens a Google Form. The URL is FEEDBACK_URL in Footer.tsx and Help.tsx.",
            ]
        )
    )

    story.append(P("Careers apply", "h2"))
    story.append(
        bullets(
            [
                "1. /careers reads content/jobs/jobs.json through src/lib/content/jobs.ts and lists published roles.",
                "2. Apply is a normal link to applyUrl. The website does not receive the application.",
            ]
        )
    )

    story.append(P("Account and data deletion", "h2"))
    story.append(
        bullets(
            [
                "1. Visitor opens /account-deletion, or an old store link such as /delete-account:any-app, which middleware redirects here.",
                "2. The app dropdown is the published apps from apps.json.",
                "3. If the reCAPTCHA site key is set, the visitor must complete it.",
                "4. Submit POSTs JSON to NEXT_PUBLIC_ACCOUNT_DELETION_ENDPOINT. Fields: fullName, email, app, appId, reason, consent, platform, and the captcha token.",
                "5. This repo does not save that request. Whatever is deployed at that URL does.",
            ]
        )
    )

    story.append(P("Blog and app pages at build time", "h2"))
    story.append(
        bullets(
            [
                "npm run build walks published apps and published blog files.",
                "app/apps/[appId]/page.tsx sets dynamicParams to false, so only ids returned by getApps() exist. An unknown id is a 404.",
                "app/sitemap.ts lists the public URLs for search engines.",
                "Blog HTML is produced with the remark library from the markdown body. Frontmatter is not shown as article text.",
            ]
        )
    )

    story.append(P("11. A map of the request", "h1"))
    story.append(
        P(
            "Browser to Next.js page (pages/ or app/) to a screen in src/screens/ to content JSON or Markdown through src/lib/content/. Header and Footer wrap the screen."
        )
    )
    story.append(P("Partner form to the Lambda URL to Google Sheets."))
    story.append(P("Help form to the visitor's email app."))
    story.append(P("Account deletion form to the deletion endpoint, with reCAPTCHA when configured."))
    story.append(P("Job Apply and feedback buttons to Google Forms."))
    story.append(Spacer(1, 8))
    story.append(
        callout(
            "<b>Local check:</b> npm install, then npm run dev. The site opens on the Next dev server. Content edits to JSON and Markdown show up after a refresh in dev. A brand new app id still needs the asset import in appAssets.ts or the picture will not resolve."
        )
    )

    story.append(P("12. Files worth bookmarking", "h1"))
    story.append(
        table(
            ["Question", "Start here"],
            [
                ["What URLs exist?", "pages/ and app/, plus redirects in next.config.mjs"],
                ["What does this page look like?", "src/screens/"],
                ["Header or footer?", "src/components/Header.tsx and Footer.tsx"],
                ["Add a blog, job, or person?", "content/blogs, content/jobs/jobs.json, content/team/team.json"],
                ["Add or edit an app?", "content/apps/apps.json, then appAssets.ts, then app-details.json"],
                ["Change a privacy policy?", "content/apps/legal/ for apps, src/screens/Privacy.tsx for the company"],
                ["Partner form fields and rules?", "src/lib/partnerForm.ts and src/components/PartnerForm.tsx"],
                ["Where do partner rows go?", "lambda/partner-application/index.js"],
                ["Why did validate fail?", "content/README.md and scripts/validate-content.ts"],
            ],
            [2.5 * inch, 4.6 * inch],
        )
    )

    doc.build(story, onFirstPage=header_footer, onLaterPages=header_footer)
    print(OUT)


if __name__ == "__main__":
    build()

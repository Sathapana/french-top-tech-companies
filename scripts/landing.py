"""The home page: a funnel into the MCP server, in French and English.

One minimalist page (white, black and the blue) that gets a reader to connect
their agent: the mascot above a headline with no figure in it, one agent's
logo swapping inside the sentence, the button going down to the link, GitHub
beside it, three figures, three steps, the questions. The page is whole
without JavaScript; web/landing.js adds the mascot, the swapping logo, the
live figures, the copy button and the theme.

site.py owns the head (icons, analytics, link previews) and passes it in, so
this module needs nothing from it and can be previewed on its own.
company_pages.py writes its pages inside the same shell().
"""

from __future__ import annotations

import html
import re

REPO = "https://github.com/Sathapana/french-top-tech-companies"
MCP = "french-top-tech-companies.vercel.app/mcp"

# (name, logo in web/agents/), in the order the maintainer ranks them at applying.
AGENTS = [("Instinct", "instinct.jpg"), ("Claude Code", "claude-code.png"), ("Codex", "codex.png"),
          ("Cursor", "cursor.png"), ("Hermes", "hermes.png"), ("Grok", "grok.jpg")]

GITHUB_ICON = ('<svg viewBox="0 0 16 16" aria-hidden="true"><path fill="currentColor" d="M8 0C3.58 0 0 3.58 0 8'
               'c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94'
               '-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66'
               '.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12'
               ' 0 0 .67-.21 2.2.82a7.6 7.6 0 0 1 4 0c1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82'
               ' 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46'
               '.55.38A8.01 8.01 0 0 0 16 8c0-4.42-3.58-8-8-8Z"/></svg>')
STAR_ICON = ('<svg viewBox="0 0 16 16" aria-hidden="true"><path fill="currentColor" '
             'd="M8 .8l2.2 4.6 5 .7-3.6 3.5.9 5L8 12.2l-4.5 2.4.9-5L.8 6.1l5-.7Z"/></svg>')
ARROW_ICON = ('<svg viewBox="0 0 16 16" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" '
              'stroke-linecap="round" stroke-linejoin="round"><path d="M3 8h10M9 4l4 4-4 4"/></svg>')
SUN_ICON = ('<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" '
            'stroke-linecap="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M4.9 '
            '4.9l1.4 1.4M17.7 17.7l1.4 1.4M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>')
MOON_ICON = ('<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" '
             'stroke-linecap="round" stroke-linejoin="round"><path d="M20 14.5A8 8 0 0 1 9.5 4 8 8 0 1 0 20 14.5Z"/></svg>')

# The page's words. **Two asterisks** around words put them in the blue; the
# answers under `faq` take none. `sub` holds {agent} where the swapping logo
# goes; an answer may hold {readme}, the link to the README. `search` is the
# <title>, written for what people type into a search engine; `title` is the
# headline a link preview shows.
TEXT = {
    "fr": {
        "name": "French Top Tech Companies",
        "title": "Postulez à des milliers d'offres tech avec votre agent · French Top Tech Companies",
        "search": ("Emploi tech et data à Paris, en France et en remote : votre agent IA postule pour vous "
                   "· French Top Tech Companies"),
        "description": ("Serveur MCP gratuit pour Claude Code, Codex ou Cursor : votre agent cherche des offres "
                        "tech et data à Paris, en France ou en remote, et postule avec votre accord."),
        "h1": "Postulez à **des milliers d'offres** tech avec votre agent",
        "sub": "Laissez {agent} postuler pour vous. **Gratuit.**",
        "agents": "votre agent", "cta": "Connectez-le à votre agent", "github": "Voir sur GitHub",
        "stars": "{n} étoiles sur GitHub", "theme": "Mode clair ou sombre",
        "mascot": "Mascotte : un personnage à deux yeux et six bras qui envoie des CV",
        "stats": ("appels d'agents, en direct", "offres ouvertes aujourd'hui", "entreprises"),
        "connect": ("Connectez-le", "Une minute, avec l'agent que vous utilisez déjà.",
                    "Collez-le dans le chat de votre agent, ou ajoutez-le comme serveur MCP. "
                    "**Sans inscription ni clé.**"),
        "copy": "Copier", "copied": "Copié",
        "how": ("Comment ça marche", "Votre agent fait le travail, vous décidez."),
        "steps": (("Connectez-le", "Un lien dans votre agent. **Sans inscription, sans clé, rien à installer.**"),
                  ("Demandez des offres", "« Data scientist à Paris ou en remote » : il cherche parmi les offres "
                                          "du jour, **Paris et remote en premier**."),
                  ("Postulez avec votre accord", "Il remplit le formulaire à partir de votre CV, vous demande ce "
                                                 "qu'il ne sait pas et n'envoie **qu'une fois que vous validez**.")),
        "faq_title": "Questions fréquentes",
        "faq": (("C'est gratuit ?", "Oui. Ni inscription, ni clé, rien à installer : c'est un lien que vous "
                 "ajoutez à votre agent."),
                ("Pour quels métiers ?", "La data, le machine learning et l'IA en premier, et tous les autres "
                 "postes ouverts : ingénierie, produit, design, ventes, marketing et le reste."),
                ("Quelles entreprises ?", "Des employeurs qui recrutent à Paris, en France ou en remote ouvert à "
                 "la France ou à l'Europe : start-up d'IA, tech parisienne, grands groupes de la santé, de "
                 "l'énergie, de la finance et du conseil, et les bureaux français des géants de la tech."),
                ("Envoie-t-il des candidatures sans me demander ?", "Non. Il vous montre la candidature complète "
                 "et ne l'envoie que si vous dites oui."),
                ("Invente-t-il des réponses ?", "Non. Il remplit avec ce que dit votre CV et vous demande le "
                 "reste. Les questions d'opinion, c'est à vous d'y répondre."),
                ("Quelles données sont conservées ?", "Aucune. Votre CV, vos réponses et vos candidatures restent "
                 "dans votre agent. Chaque appel n'est compté que comme une statistique anonyme."),
                ("D'où viennent les offres ?", "Des sites carrières des entreprises elles-mêmes, lus chaque "
                 "jour : postes à Paris et en France, ou en remote ouverts à la France ou à l'Europe."),
                ("Avec quels agents ça marche ?", "Avec tous ceux qui prennent en charge MCP : Claude Code, "
                 "Codex, Cursor, Hermes, Grok, Instinct et les autres."),
                ("Ça ne marche pas, que faire ?", "Le README sur {readme} explique pas à pas comment le "
                 "connecter et bien l'utiliser.")),
        "readme": "GitHub", "legal": "Mentions légales et confidentialité",
    },
    "en": {
        "name": "French Top Tech Companies",
        "title": "Apply to thousands of tech jobs with your agent · French Top Tech Companies",
        "search": "Tech and data jobs in Paris, France and remote: your AI agent applies for you · French Top Tech Companies",
        "description": ("A free MCP server for Claude Code, Codex or Cursor: your agent finds tech and data jobs "
                        "in Paris, in France or remote and applies with your yes."),
        "h1": "Apply to **thousands of tech jobs** with your agent",
        "sub": "Have {agent} apply for you. **Free.**",
        "agents": "your agent", "cta": "Connect it to your agent", "github": "See it on GitHub",
        "stars": "{n} stars on GitHub", "theme": "Light or dark mode", "mascot": "Mascot: a figure with two eyes and six arms sending CVs",
        "stats": ("agent calls, live", "open postings today", "companies"),
        "connect": ("Connect it", "One minute, with the agent you already use.",
                    "Paste it into your agent's chat, or add it as an MCP server. **No sign-up, no keys.**"),
        "copy": "Copy", "copied": "Copied",
        "how": ("How it works", "Your agent does the work, you decide."),
        "steps": (("Connect it", "One link in your agent. **No sign-up, no keys, nothing to install.**"),
                  ("Ask it for jobs", "“Data scientist in Paris or remote”: it searches today's postings, **Paris and "
                                      "remote first**."),
                  ("Apply with your yes", "It fills in the form from your CV, asks you what it does not know and "
                                          "sends **only when you approve**.")),
        "faq_title": "Questions",
        "faq": (("Is it free?", "Yes. No sign-up, no keys and nothing to install: it is a link you add to your agent."),
                ("Which roles are there postings for?", "Data, machine learning and AI first, and every other role "
                 "the companies have open: engineering, product, design, sales, marketing and the rest."),
                ("Which companies are in it?", "Employers hiring in Paris, in France or remote open to France or "
                 "Europe: AI start-ups, Paris tech, large groups in health, energy, finance and consulting, and "
                 "the French offices of big tech."),
                ("Does it send applications without asking me?", "No. It shows you the whole application and sends "
                 "it only when you say yes."),
                ("Does it make up answers?", "No. It fills in what your CV says and asks you for the rest, opinion "
                 "questions are yours to answer."),
                ("What data of mine is stored?", "None. Your CV, your answers and your applications stay with your "
                 "agent, each call is only counted as an anonymous statistic."),
                ("Where do the postings come from?", "From the companies' own job boards, read every day: roles in "
                 "Paris and France, or remote ones open to France or Europe."),
                ("Which agents does it work with?", "Any that supports MCP: Claude Code, Codex, Cursor, Hermes, "
                 "Grok, Instinct and the rest."),
                ("It is not working. What do I do?", "{readme} explains step by step how to connect it and how "
                 "to use it well.")),
        "readme": "GitHub", "legal": "Legal and privacy",
    },
}


def ink(text: str) -> str:
    """Escaped, with **words** in the blue."""
    return re.sub(r"\*\*(.+?)\*\*", r"<mark>\1</mark>", html.escape(text))


def grouped(n: int, lang: str) -> str:
    # French groups thousands with a narrow no-break space.
    return f"{n:,}".replace(",", "\u202f" if lang == "fr" else ",")


def faq_ld(lang: str) -> dict:
    """The questions as schema.org FAQPage, answers in plain text."""
    t = TEXT[lang]
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q,
         "acceptedAnswer": {"@type": "Answer", "text": a.replace("{readme}", f"GitHub ({REPO})")}}
        for q, a in t["faq"]]}


def site_ld(lang: str, url: str) -> dict:
    """The site and the server as schema.org WebSite and SoftwareApplication:
    Google takes the name it shows beside a result from the first."""
    t = TEXT[lang]
    return {"@context": "https://schema.org", "@graph": [
        {"@type": "WebSite", "name": t["name"], "url": url, "inLanguage": lang},
        {"@type": "SoftwareApplication", "name": t["name"], "description": t["description"], "url": url,
         "applicationCategory": "BusinessApplication", "operatingSystem": "Any", "isAccessibleForFree": True,
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}}]}


def cta(lang: str) -> str:
    """The one blue button, which goes down to the link."""
    return f'<a class="cta" href="#connecter" data-track="cta">{html.escape(TEXT[lang]["cta"])} {ARROW_ICON}</a>'


def connect(lang: str) -> str:
    """The section with the link to copy, the one thing every page asks for."""
    t = TEXT[lang]
    e = html.escape
    logos = "".join(f'<img src="/agents/{file}" alt="{e(name)}" title="{e(name)}" width="28" height="28" '
                    f'loading="lazy">' for name, file in AGENTS)
    return f"""<section class="block" id="connecter">
  <h2>{e(t['connect'][0])}</h2><p>{e(t['connect'][1])}</p>
  <div class="one">
    <button class="copy" type="button" data-copy="https://{MCP}"><code>{MCP}</code><span>{e(t['copy'])}</span></button>
    <small>{ink(t['connect'][2])}</small>
    <div class="logos">{logos}</div>
  </div>
</section>"""


def shell(lang: str, *, title: str, share: str, description: str, head: str, version: str,
          paths: dict[str, str], header: str, sections: str) -> str:
    """A whole document around one page's `header` and `sections`: the top bar,
    the footer, the stylesheet and the scripts. `title` is the <title> and
    `share` the headline of a link preview; `head` is everything site.py puts
    in <head> after them; `paths` is the page's address in each language, for
    the switch; `version` goes on the asset URLs."""
    t = TEXT[lang]
    e = html.escape
    langs = " / ".join(f'<b>{code.upper()}</b>' if code == lang else f'<a href="{path}" hreflang="{code}">{code.upper()}</a>'
                       for code, path in paths.items())
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{e(t['name'])}">
<meta property="og:title" content="{e(share)}">
<meta property="og:description" content="{e(description)}">
<meta name="color-scheme" content="light dark">
<script>try {{ const t = localStorage.getItem("theme"); if (t) document.documentElement.dataset.theme = t; }} catch (_) {{}}</script>
{head}
<link rel="preload" href="/fonts/InterTight-Variable.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/landing.css?v={version}">
</head>
<body data-lang="{lang}" data-say-copy="{e(t['copy'])}" data-say-copied="{e(t['copied'])}" data-mascot="{e(t['mascot'])}">
<div class="page">
<nav class="nav wrap">
  <span class="langs">{langs}</span>
  <a class="brand" href="/{lang}/">{e(t['name'])}</a>
  <button type="button" id="theme" title="{e(t['theme'])}" aria-label="{e(t['theme'])}"><span class="sun">{SUN_ICON}</span>/<span class="moon">{MOON_ICON}</span></button>
</nav>
<header class="center">
{header}
</header>
<main>
{sections}
</main>
<footer class="foot wrap"><span>{e(t['name'])}</span><span><a href="{REPO}" target="_blank" rel="noopener">GitHub</a><a href="/{lang}/legal/">{e(t['legal'])}</a></span></footer>
</div>
<script src="/mascot.js?v={version}" defer></script>
<script src="/landing.js?v={version}" defer></script>
</body>
</html>
"""


def page(lang: str, *, head: str, stars: int | None, version: str) -> str:
    """One language's home page. `stars` is the repo's count at build time
    (the script brings it up to date); `head` and `version` are shell()'s."""
    t = TEXT[lang]
    e = html.escape
    logos = "".join(f'<span{" data-on" if i == 0 else ""}><img src="/agents/{file}" alt="{e(name)}" '
                    f'width="32" height="32"></span>' for i, (name, file) in enumerate(AGENTS))
    agent = f'<span class="rot" data-rot role="img" aria-label="{e(t["agents"])}">{logos}</span>'
    count = (f'<em title="{e(t["stars"].replace("{n}", grouped(stars, lang)))}">{STAR_ICON}'
             f'<span data-stars>{grouped(stars, lang)}</span></em>') if stars else ""
    github = (f'<a class="btn2" href="{REPO}#readme" target="_blank" rel="noopener" data-track="github">'
              f'{GITHUB_ICON}{e(t["github"])}{count}</a>')
    stat = lambda key, label: f'<div data-stat="{key}"><b>&nbsp;</b><span>{e(label)}</span></div>'
    steps = "".join(f'<li><i>{k}</i><div><b>{e(a)}</b><p>{ink(b)}</p></div></li>'
                    for k, (a, b) in enumerate(t["steps"], 1))
    readme = f'<a href="{REPO}#readme" target="_blank" rel="noopener">{t["readme"]}</a>'
    faq = "".join(f'<details><summary>{e(q)}</summary><p>{e(a).replace("{readme}", readme)}</p></details>'
                  for q, a in t["faq"])
    header = f"""  <div class="scene" data-scene></div>
  <h1>{ink(t['h1'])}</h1>
  <p class="sub">{ink(t['sub']).replace("{agent}", agent)}</p>
  <div class="btns">{cta(lang)}{github}</div>
  <div class="stats">{stat("calls", t['stats'][0])}{stat("postings", t['stats'][1])}{stat("companies", t['stats'][2])}</div>"""
    sections = f"""{connect(lang)}
<section class="block">
  <h2>{e(t['how'][0])}</h2><p>{e(t['how'][1])}</p>
  <ol class="steps">{steps}</ol>
</section>
<section class="block faq">
  <h2>{e(t['faq_title'])}</h2>
  {faq}
</section>"""
    return shell(lang, title=t["search"], share=t["title"], description=t["description"], head=head,
                 version=version, paths={"fr": "/fr/", "en": "/en/"}, header=header, sections=sections)

"""Build the bilingual static catalog with Python 3.11+. Run from any directory."""
from html import escape as esc
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CASES = json.loads(Path(__file__).with_name("examples.json").read_text(encoding="utf8"))
REPO = "https://github.com/pablomadriaga/agents"
WEB = "https://pablomadriaga.github.io/agents/"
BLOB = REPO + "/blob/main/"
LIB = BLOB + "agents-skills/"
UP = "https://github.com/pablomadriaga/modern-dev-guidance"
TAG = "skill-v" + next(c["version"] for c in CASES if c["id"] == "modern-dev-guidance")
RELEASE = UP + "/blob/" + TAG + "/"
SKILL = RELEASE + "skill/modern-dev-guidance/"
GUIDES = UP + "/blob/main/catalog/"
ZIP = UP + "/releases/download/" + TAG + "/modern-dev-guidance.zip"


def link(url, label):
    return f'<a href="{esc(url)}">{esc(label)}</a>'


def search(c):
    cmd = "python -X utf8 -B scripts/buscar.py"
    return f'{cmd} "{c["query"]}" -k 2\n{cmd} --leer {c["ref"]}'


def sources(c):
    if c["id"] == "modern-dev-guidance":
        return (SKILL + "SKILL.md", GUIDES + "TREE.md",
                LIB + "arboles/modern-dev-guidance.md", GUIDES + c["path"])
    base = LIB + c["id"] + "/"
    if c["id"] == "producto-ux":
        return (base + "SKILL.md", base + "references/INDICE.md",
                LIB + "arboles/producto-ux.md", base + c["path"])
    if c["id"] == "terri-mation":
        return (base + "SKILL.md", base + "SKILL.md#elegí-y-leé-la-rama-antes-de-responder",
                LIB + "arboles/terri-mation.md", base + c["path"])
    if c["id"] == "apren-do":
        return (base + "SKILL.md", base + "pedagogia/README.md",
                LIB + "arboles/apren-do.md", base + c["path"])
    return (base + "SKILL.md", base + "references/MAPA.md",
            LIB + "arboles/" + c["id"] + ".md", base + "references/" + c["path"])


def page(lang, case=None):
    es = lang == "es"
    def t(en, spanish):
        return spanish if es else en
    prefix = "es/" if es else ""
    suffix = case["id"] + ".html" if case else ""
    other = "../" if es else "es/"
    css = "../style.css" if es else "style.css"
    home = "index.html"
    guide = BLOB + t("CONTRIBUTING.md", "CONTRIBUTING.es.md")
    catalog = LIB + t("CATALOG.md", "README.md")
    title = case["name"] if case else t("Nine libraries for AI agents", "Nueve bibliotecas para agentes")
    description = case[lang]["about"] if case else t(
        "Give Codex, Claude Code or another agent a problem. Follow the references it opens and check the decision it makes.",
        "Planteale un problema a Codex, Claude Code u otro agente. Seguí las referencias que abre y comprobá la decisión que toma.")
    path = prefix + (suffix or home)
    head = f"""<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)} · Agents</title><meta name="description" content="{esc(description)}">
<link rel="canonical" href="{WEB + prefix + suffix}">
<link rel="alternate" hreflang="en" href="{WEB + suffix}"><link rel="alternate" hreflang="es" href="{WEB}es/{suffix}">
<link rel="stylesheet" href="{css}"></head><body>
<header><a class="brand" href="{home}">Agents<span>.</span></a><nav aria-label="{t('Main','Principal')}">
<a hreflang="{t('es','en')}" lang="{t('es','en')}" href="{other + (suffix or home)}">{t('Español','English')}</a>
{link(guide,t('Contribute','Colaborar'))}{link(REPO,'GitHub')}</nav></header><main>"""
    foot = f"""</main><footer>{link(home,t('All libraries','Bibliotecas'))}{link(catalog,t('Installation','Instalación'))}
{link(REPO+'/contribute',t('First tasks','Primeras tareas'))}{link(BLOB+'THIRD_PARTY_NOTICES.md','Apache 2.0')}
{link(BLOB+'CONTRIBUTORS.md',t('Credits','Créditos'))}</footer></body></html>"""
    if not case:
        rows = []
        for i, c in enumerate(CASES, 1):
            d = c[lang]
            rows.append(f"""<li><a class="row" href="{c['id']}.html"><span class="num">0{i}</span>
<strong>{esc(c['name'])}</strong><span>{esc(d['title'])}</span><b aria-hidden="true">→</b></a></li>""")
        body = f"""<section class="intro"><div><small>{t('Field guide','Guía de uso')} / 01–{len(CASES):02d}</small>
<h1>{esc(title)}</h1></div><div><p>{esc(description)}</p><p class="muted">{t(
'Eight libraries here are mainly in Spanish. Each walkthrough links to a method. Try apren-do to learn while building a project. Modern Dev Guidance ships separately and reads its guides online.',
'Cada recorrido incluye un pedido y un enlace al método. Con apren-do podés aprender mientras construís un proyecto. Modern Dev Guidance se distribuye por separado y consulta sus guías en línea.')}</p>
{link(catalog,t('Installation and full file trees','Instalación y árboles completos'))}</div></section>
<ol>{''.join(rows)}</ol><aside><h2>{t('Where did the answer go wrong?', '¿Dónde falló la respuesta?')}</h2>
<p>{t('A useful report can be three lines. Tell us what you asked, which file the agent opened and which decision you would change. Remove private details.',
'Un aporte útil puede ocupar tres líneas. Contanos qué pediste, qué archivo abrió el agente y qué decisión cambiarías. Omití datos privados.')}</p>
{link(REPO+'/issues/new/choose',t('Share a case','Compartir un caso'))} · {link(REPO+'/discussions',t('Discuss a question','Conversar'))}</aside>"""
    else:
        c = case
        d = c[lang]
        external = c["id"] == "modern-dev-guidance"
        version = c.get("version", "3.2.1")
        entry, subject, tree, method = sources(c)
        subject_label = t('Online guides','Guías en línea') if external else t('Subject map','Mapa temático')
        setup = catalog
        evidence = t('These are checks for your run. The published trials separate finding a procedure from applying it.','Estos criterios sirven para revisar tu ejecución. Los ensayos publicados separan encontrar el procedimiento de aplicarlo.')
        install = link(ZIP,t('Download skill ZIP','Descargar ZIP de la skill') + ' ' + version) if external else (
            '<pre><code>npx skills@1.10.1 add pablomadriaga/agents --skill '+c["id"]+'</code></pre>')
        requirements = t(
            'Run this with npm in your project and choose an agent. Local search uses Python 3.11+.',
            'Ejecutá el comando con npm en tu proyecto y elegí el agente. El buscador usa Python 3.11 o posterior.')
        if external:
            setup = t(catalog + "#install", LIB + "modern-dev-guidance/README.md")
            evidence = t('Check whether the agent read the test record before reporting results.',
                         'Comprobá si el agente leyó el registro de pruebas antes de informar resultados.')
            requirements = t('Extract the entire modern-dev-guidance folder into your agent’s skills directory. The guides update independently on GitHub.',
                             'Extraé la carpeta completa modern-dev-guidance en el directorio de skills de tu agente. Las guías se actualizan por separado en GitHub.')
            record = method.rsplit("/", 1)[0] + "/" + c["verification"]
            trace = t('Find WorkManager in the online guides. Compare the official minimum with the manifest merger results.',
                      'Buscá WorkManager en las guías en línea. Compará el mínimo oficial con los resultados de la fusión de manifiestos.')
            official = link("https://developer.android.com/jetpack/androidx/releases/work#2.12.0",
                            t('Android release notes', 'Notas de Android'))
            reference = f'<p>{trace}</p>{official} · {link(record, t("Test record", "Registro de pruebas"))} · '
        elif c["id"] == "producto-ux":
            requirements = t('Choose an agent and scope when prompted. Local search and checks use Python 3.10+. The skill asks the agent to research current sources online.',
                             'Elegí el agente y el alcance cuando te lo pida. El buscador y los controles usan Python 3.10 o posterior. La skill pide al agente investigar fuentes actuales en internet.')
            evidence = t('Try the two versions in separate chats. Check which facts the agent uses in each message.',
                         'Probá las dos versiones en conversaciones separadas. Revisá qué hechos usa el agente en cada mensaje.')
            trace = t('Run this inside the installed folder. The Spanish query should find guide 06 and its worked example.',
                      'Desde la carpeta instalada, probá esta consulta. Debería llevarte a la guía 06 y su ejemplo resuelto.')
            cmd = f'python -X utf8 -B scripts/buscar.py "{c["query"]}"'
            reference = f'<p>{trace}</p><pre><code>{esc(cmd)}</code></pre>'
        elif c["id"] == "terri-mation":
            requirements = t('Choose your agent when prompted. The entry point links directly to 15 Markdown procedures.',
                             'Elegí tu agente cuando te lo pida. La entrada enlaza directamente a 15 procedimientos en Markdown.')
            trace = t('Try the request without naming the skill. Check whether the agent opens the policy guide and identifies the practice you described.',
                      'Probá el pedido sin nombrar la skill. Comprobá si el agente abre la guía de políticas territoriales y reconoce la práctica que describiste.')
            reference = f'<p>{trace}</p>'
        elif c["id"] == "apren-do":
            requirements = t('Run this with npm in your project and choose an agent. The eight guides use Markdown and need no search tool.',
                             'Ejecutá el comando con npm en tu proyecto y elegí el agente. Las ocho guías se leen directamente en Markdown.')
            trace = t('Open the guide map and follow “Check a claim against another explanation”. Compare your result with the example.',
                      'En el mapa, seguí «¿Cómo compruebo lo que me dijo el agente?». Compará tu resultado con el ejemplo.')
            reference = f'<p>{trace}</p>'
        else:
            reference = f"""<p>{t('Run both commands inside the installed folder. In the linked edition the first search returns the target at position','Ejecutá ambos comandos dentro de la carpeta instalada. En la edición enlazada la búsqueda devuelve el destino en la posición')}
{c['rank']}. {t('The second command opens it by ID. Compare it with what your agent actually read.','El segundo comando lo abre por identificador. Comparalo con lo que efectivamente leyó el agente.')}</p>
<pre><code>{esc(search(c))}</code></pre>"""
        report = UP+'/issues' if external else REPO+'/issues/new/choose'
        body = f"""<article><small>{esc(d['area'])} / {version}</small><h1>{esc(c['name'])}</h1><p>{esc(description)}</p>
<nav class="refs" aria-label="{t('Library','Biblioteca')}">{link(entry,'SKILL.md')}{link(subject,subject_label)}
{link(tree,str(c['files'])+t(' files',' archivos'))}</nav>
<h2>{t('Install','Instalar')}</h2><p>{requirements} {link(setup,t('Manual setup','Instalación manual'))}</p>{install}
<h2>{esc(d['title'])}</h2><p>{t('Start a new chat. To select this skill explicitly, prefix the request with','Abrí un chat nuevo. Para elegir esta skill, anteponé al pedido')}
<code>&#36;{c['id']}</code> (Codex) {t('or','o')} <code>/{c['id']}</code> (Claude Code).</p>
<blockquote>{esc(d['prompt'])}</blockquote><details><summary>{t('Check the decision','Comprobar la decisión')}</summary><p>{esc(d['check'])}</p>
<p>{evidence} {link(catalog+'#'+t('evidence','cómo-probar-una-skill'),t('Test guide','Guía de prueba'))} · {link(LIB+'REVISION.md',t('Published results (Spanish)','Resultados publicados'))}</p></details>
<h2>{t('Trace the reference','Seguir la referencia')}</h2>{reference}{link(method,t('Read the source passage','Leer la referencia'))}
<aside><h2>{t('Try a second case','Probá otro caso')}</h2><p>{esc(d['help'])}</p>{link(report,t('Share an anonymized result','Compartir un resultado anonimizado'))}</aside></article>"""
    return "docs/" + path, head + body + foot + "\n"


def pages():
    return dict(page(lang, case) for lang in ("en", "es") for case in [None, *CASES])


if __name__ == "__main__":
    for filename, content in pages().items():
        dest = ROOT / filename
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(content, encoding="utf8", newline="\n")

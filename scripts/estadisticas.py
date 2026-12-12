"""Genera las tarjetas de Terminal Pixel. Solo usa la biblioteca estándar de Python."""
from base64 import b64decode
from collections import Counter
from datetime import datetime
from html import escape
import json
import os
from pathlib import Path
from time import sleep
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen
from zoneinfo import ZoneInfo


QUERY = """
query Actividad($login: String!) {
  user(login: $login) {
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      totalRepositoriesWithContributedCommits
      contributionCalendar {
        totalContributions
        weeks { contributionDays { contributionCount date } }
      }
    }
  }
}
"""
MINT, PURPLE, PINK, BLUE, GOLD, GREEN = (
    "#77eed8", "#c5abff", "#ffacd3", "#8edaff", "#ffd089", "#a6e9a2"
)
COLORS = (MINT, PURPLE, PINK, BLUE, GOLD, GREEN)
MONTHS = "ene feb mar abr may jun jul ago sep oct nov dic".split()
PAPER = "#f7f6ff"
INK = "#171831"


def api(endpoint, body=None):
    """Consulta GitHub. Los parámetros nunca provienen de las tarjetas generadas."""
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "Terminal-Pixel"}
    if body is not None:
        headers["Content-Type"] = "application/json"
    token = os.environ.get("GH_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    request = Request("https://api.github.com/" + endpoint,
                      data=json.dumps(body).encode() if body is not None else None,
                      headers=headers)
    for attempt in range(3):
        try:
            with urlopen(request, timeout=25) as response:
                result = json.load(response)
            if isinstance(result, dict) and result.get("errors"):
                raise RuntimeError(result["errors"][0]["message"])
            return result
        except (URLError, TimeoutError) as error:
            if attempt == 2 or (isinstance(error, HTTPError) and error.code < 500 and error.code != 429):
                raise
            sleep(2 ** (attempt + 1))


def activity(login):
    payload = api("graphql", {"query": QUERY, "variables": {"login": login}})
    stats = payload["data"]["user"]["contributionsCollection"]
    calendar = stats["contributionCalendar"]
    days = {d["date"] for week in calendar["weeks"] for d in week["contributionDays"]
            if d["contributionCount"] > 0}
    return {
        "contribuciones": calendar["totalContributions"],
        "Commits": stats["totalCommitContributions"],
        "Pull requests": stats["totalPullRequestContributions"],
        "Días activos": len(days),
        "Repos con commits": stats["totalRepositoriesWithContributedCommits"],
    }


# Nombres habituales de los kernels. No se ejecutan ni se publican las celdas.
KERNELS = {
    "python": "Python", "python3": "Python", "ipython": "Python",
    "r": "R", "ir": "R", "julia": "Julia", "scala": "Scala", "sql": "SQL",
    "javascript": "JavaScript", "typescript": "TypeScript", "java": "Java",
    "c": "C", "c++": "C++", "cpp": "C++", "ruby": "Ruby", "go": "Go",
    "bash": "Shell", "shell": "Shell", "rust": "Rust", "haskell": "Haskell",
}


def notebook_code(document):
    meta = document.get("metadata") or {}
    info = meta.get("language_info") or {}
    kernel = meta.get("kernelspec") or {}
    default = info.get("name") or kernel.get("language") or kernel.get("name") or ""
    counts = Counter()
    for cell in document.get("cells", []):
        if cell.get("cell_type") != "code":
            continue
        editor = (cell.get("metadata") or {}).get("vscode") or {}
        raw = editor.get("languageId") or default
        lang = KERNELS.get(str(raw).strip().lower(), "Sin identificar")
        source = "".join(cell.get("source") or [])
        if source.strip():
            counts[lang] += len(source.encode("utf-8"))
    return counts


def notebooks(owner, name, branch):
    url = f"repos/{owner}/{name}/git"
    tree = api(f"{url}/trees/{quote(branch, safe='')}?recursive=1")
    if tree.get("truncated"):
        raise ValueError("GitHub entregó un árbol incompleto. Se conserva el último resultado.")
    result = Counter()
    skipped = 0
    for item in tree["tree"]:
        if item["type"] != "blob" or not item["path"].lower().endswith(".ipynb"):
            continue
        if ".ipynb_checkpoints" in item["path"].split("/"):
            continue
        if item.get("size", 0) > 20_000_000:
            skipped += 1
            continue
        blob = api(f"{url}/blobs/{item['sha']}")
        try:
            doc = json.loads(b64decode(blob["content"]))
            if not isinstance(doc.get("cells"), list):
                skipped += 1
                continue
            result.update(notebook_code(doc))
        except (ValueError, AttributeError, TypeError):
            skipped += 1
    return result, skipped


def language_counts(login):
    """Una página puede incluir forks. Paginar antes de filtrarlos."""
    owner = quote(login, safe="")
    counts = Counter()
    github = Counter()
    omitted = 0
    page = 1
    n_repos = 0
    while True:
        repos = api(f"users/{owner}/repos?type=owner&sort=full_name&per_page=100&page={page}")
        for repo in repos:
            if (repo["private"] or repo["fork"] or repo["name"].casefold() == login.casefold()
                    or repo["owner"]["login"].casefold() != login.casefold()
                    or repo.get("visibility", "public") != "public"):
                continue
            name = quote(repo["name"], safe="")
            languages = api(f"repos/{owner}/{name}/languages")
            if any(type(v) is not int or v < 0 for v in languages.values()):
                raise ValueError("Respuesta de lenguajes inesperada")
            if languages:
                n_repos += 1
                github.update(languages)
                if languages.pop("Jupyter Notebook", 0):
                    code, skipped = notebooks(owner, name, repo["default_branch"])
                    counts.update(code)
                    omitted += skipped
                counts.update(languages)
        if len(repos) < 100:
            break
        page += 1
    if not counts.total():
        raise ValueError("GitHub no devolvió lenguajes. Se conserva la última publicación.")
    return counts, n_repos, github, omitted


def ordered(counts):
    return sorted(((k, v) for k, v in counts.items() if v), key=lambda kv: (-kv[1], kv[0]))


def top(counts):
    rows = ordered(counts)
    if len(rows) > 6:
        rows = rows[:5] + [("Otros", sum(v for _, v in rows[5:]))]
    return rows


def pct(value, total):
    if value * 1000 < total:
        return "<0,1 %"
    return f"{100 * value / total:.1f} %".replace(".", ",")


def number(value):
    return format(value, ",").replace(",", ".")


def box(x, y, w, h, color, radius=0, attrs=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{color}" {attrs}/>'


def label(x, y, text, size=32, color=PAPER, bold=False, right=False):
    anchor = "end" if right else "start"
    weight = 700 if bold else 400
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" '
            f'font-weight="{weight}" fill="{color}">{escape(str(text))}</text>')


def pixel(x, y, s, rows, palette, klass=""):
    """Convierte un sprite de píxeles a trazos SVG sin dependencias externas."""
    result = []
    for key, color in palette.items():
        p = "".join(f"M{i} {j}h1v1h-1Z" for j, row in enumerate(rows)
                    for i, cell in enumerate(row) if cell == key)
        if p:
            result.append(f'<path fill="{color}" d="{p}"/>')
    return (f'<g transform="translate({x} {y}) scale({s})" shape-rendering="crispEdges">'
            f'<g class="{klass}">' + "".join(result) + "</g></g>")


def shine(x, y, color, large=False):
    return pixel(x, y, 5 if large else 3, ["..x..", "..x..", "xxxxx", "..x..", "..x.."],
                 {"x": color}, "spark" if large else "spark two")


def badge(kind, color):
    if kind == "stats":
        rows = ["..ggggggggg..", "..gwwgggggg..", "gggwwgggggggg", "g.ggggggggg.g",
                "g.ggggggggg.g", ".ggggggggggg.", "...ggggggg...", "....ggggg....",
                ".....ggg.....", "......g......", "....ggggg....", "...ggggggg..."]
    else:
        rows = ["ggggggggggggg", "ggggggggggggg", "g...........g", "g.g.........g",
                "g..g........g", "g...g.......g", "g..g..wwww..g", "g.g.........g",
                "g...........g", "ggggggggggggg", ".....ggg.....", "...ggggggg..."]
    return pixel(41, 42, 5, rows, {"g": color, "w": "#fff5dc"})


def kitty():
    rows = [
        ".......mmmmmmmm.......",
        "..dd..mppppppppm..dd..",
        "..wwdmp........pmdww..",
        "..wpwwd........dwwpw..",
        "..wppwwwwwwwwwwwwppw..",
        ".mwwwwwowwwoowwowwwwm.",
        ".mwwwwwowwwwwwwowwwwm.",
        ".mwwwwwwwwwwwwwwwwwwm.",
        "pppwwwwwwwwwwwwwwwwppp",
        "pmpwwwwwwwwwwwwwwwwpmp",
        "pmpwwwwwwwwwwwwwwwwpmp",
        "pmpwwwwwwwwwwwwwwwwpmp",
        "pmpwppwwdwwwwdwwppwpmp",
        "pppwwwwwwddddwwwwwwppp",
        "...owwwwwwwwwwwwwwom..",
        "....oooooooooooooom...",
        ".............mmmm.....",
    ]
    art = pixel(509, 117, 8, rows, {"o": "#ffc79c", "m": "#c178c3", "p": "#ff99b6",
                                      "d": "#402f52", "w": "#fff2cc"})
    art += ('<g transform="translate(0 199)"><g class="eyes">'
            + box(565, -9, 16, 24, "#402f52") + box(613, -9, 16, 24, "#402f52")
            + box(565, -9, 6, 8, PAPER) + box(613, -9, 6, 8, PAPER) + "</g></g>")
    art += pixel(693, 120, 6, [".aa.aa.", "ababaaa", "aaaaaaa", ".aaaaa.", "..aaa..", "...a..."],
                 {"a": "#ff87b7", "b": "#ffe2ea"}, "float")
    return art + shine(451, 156, GOLD, True) + shine(710, 216, MINT) + shine(488, 228, PURPLE)


def svg(kind, title, desc, body, date):
    color = MINT if kind == "stats" else PURPLE
    frame = box(5, 5, 780, 550, "url(#bg)", 23, 'stroke="#383c59" stroke-width="2"')
    frame += badge(kind, GOLD if kind == "stats" else color)
    frame += label(129, 89, title, 41, color, True)
    frame += box(42, 486, 706, 2, "#373c59")
    frame += label(44, 530, "Últimos 12 meses" if kind == "stats" else "Por bytes de código",
                   27, "#c1c6e2")
    frame += label(747, 530, date, 27, "#c1c6e2", right=True)
    return f"""<svg width="790" height="560" viewBox="0 0 790 560" role="img"
 xmlns="http://www.w3.org/2000/svg" aria-labelledby="titulo detalle">
<title id="titulo">{escape(title)}</title><desc id="detalle">{escape(desc)}</desc>
<defs><linearGradient id="bg" x2="1" y2=".35">
<stop stop-color="#171b33"/><stop offset="1" stop-color="#111428"/></linearGradient></defs>
<style>
text{{font-family:Arial,Helvetica,sans-serif}}
@keyframes twinkle{{0%,100%{{opacity:1}}50%{{opacity:.24}}}}
@keyframes bob{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-1.4px)}}}}
@keyframes blink{{0%,46%,51%,100%{{transform:scaleY(1)}}47%,50%{{transform:scaleY(.14)}}}}
.spark{{animation:twinkle 3.6s ease-in-out infinite}}.two{{animation-delay:-1.8s}}
.float{{animation:bob 3s steps(3) infinite}}.eyes{{animation:blink 4.7s infinite}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>
{frame}
{body}
</svg>
"""


def stats_card(stats, date):
    total, *rows = list(stats.items())
    value = number(total[1])
    body = label(41, 203, value, min(94, 570 // len(value)), PAPER, True)
    body += label(45, 249, total[0], 36, MINT)
    body += kitty() + box(42, 282, 706, 2, "#373c59")
    body += box(386, 308, 2, 154, "#373c59")
    for i, (name, amount) in enumerate(rows):
        x = 45 if i % 2 == 0 else 425
        y = 346 + 93 * (i // 2)
        body += label(x, y, number(amount), 46, COLORS[i + 1], True)
        body += label(x, y + 34, name, 30)
    desc = "Últimos 12 meses. " + ". ".join(f"{k}: {number(v)}" for k, v in stats.items())
    return svg("stats", "Mi actividad", desc, body, date)


def language_card(counts, date):
    rows = top(counts)
    total = counts.total()
    body = shine(717, 47, MINT, True) + shine(686, 74, PINK)
    for i, (name, amount) in enumerate(rows):
        y = round(144 + (i + .5) * 350 / len(rows) - 18)
        name = name if len(name) < 29 else name[:26] + "…"
        body += label(43, y, name, 31 if len(name) < 23 else 27, PAPER, True)
        body += label(747, y, pct(amount, total), 31, COLORS[i], True, True)
        # El porcentaje es exacto al redondeo indicado. Las barras son segmentadas.
        for j in range(47):
            fill = max(0, min(1, (amount * 47 / total) - j))
            body += box(44 + j * 15, y + 11, 12, 13, "#313953", 2)
            if fill:
                body += box(44 + j * 15, y + 11, round(12 * fill, 2), 13, COLORS[i], 2)
    desc = "Por bytes de código. " + ". ".join(f"{name}: {pct(n, total)}" for name, n in rows)
    return svg("languages", "Lenguajes más usados", desc, body, date)


def publish(directory, stats, counts, n_repos, github, omitted, now):
    date = f"{now.day} {MONTHS[now.month - 1]} {now.year}"
    files = {"actividad.svg": stats_card(stats, date), "lenguajes.svg": language_card(counts, date)}
    docs = [f"# Mi actividad en GitHub · {date}", "", "## Últimos 12 meses", ""]
    docs += [f"- {key.capitalize()} · {number(value)}" for key, value in stats.items()]
    docs += ["", "## Lenguajes por volumen de código", "",
             f"GitHub detectó código en {n_repos} repositorios públicos propios. "
             "Excluyo los forks y el repositorio del perfil. Los porcentajes reflejan "
             "el contenido de estos repositorios, incluidos los aportes del equipo.", "",
             "| Lenguaje | Bytes | Porcentaje |", "| --- | ---: | ---: |"]
    for name, amount in ordered(counts):
        docs.append(f"| {escape(name)} | {number(amount)} | {pct(amount, counts.total())} |")
    docs += ["", "En los cuadernos Jupyter solo cuento el contenido de las celdas de código. "
             "Uso el lenguaje declarado en la celda o en el cuaderno. Dejo fuera el texto explicativo, "
             "las salidas, las imágenes y los puntos de control automáticos."]
    if omitted:
        docs.append(f"Cuadernos omitidos por formato incompatible o tamaño mayor a 20 MB: {omitted}.")
    docs += ["", "## Recuento original de GitHub", "",
             "GitHub agrupa los archivos de Jupyter completos bajo una sola categoría. "
             "Estos son los datos antes de separar las celdas de código.", "",
             "| Lenguaje o formato | Bytes | Porcentaje |", "| --- | ---: | ---: |"]
    for name, amount in ordered(github):
        docs.append(f"| {escape(name)} | {number(amount)} | {pct(amount, github.total())} |")
    files["README.md"] = "\n".join(docs) + "\n"
    for path, content in files.items():
        (directory / path).write_text(content, encoding="utf-8")


def main():
    owner = os.environ["GITHUB_REPOSITORY_OWNER"]
    stats = activity(owner)
    counts, n_repos, github, omitted = language_counts(owner)
    directory = Path("tarjetas")
    directory.mkdir(exist_ok=True)
    publish(directory, stats, counts, n_repos, github, omitted, datetime.now(ZoneInfo("America/Bogota")))


if __name__ == "__main__":
    main()

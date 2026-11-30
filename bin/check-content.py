#!/usr/bin/env python3
"""Gate de conteudo dos posts: torna verificavel a parte mecanica do site-content.

Roda como parte do `make test`, junto com o build. O build pega template
quebrado; este pega o texto fora das regras da casa (os "AI tells" que a skill
site-content proibe) e frontmatter incompleto.

Existe pelo mesmo motivo do Makefile (ver C29 no DECISOES.md do Hermes): sem um
gate factual, o review do motor aprova na palavra do modelo. Regra que so vive
numa skill e conselho; regra que roda no gate e limite.

    bin/check-content.py            # falha (exit 1) se houver erro
    bin/check-content.py --quiet    # so imprime problemas

Nota: A regra das estruturas retóricas binárias ('Não é apenas X, é Y')
aplica-se retroativamente apenas como aviso, gerando erro apenas em
posts novos, definidos pelo CORTE_BINARIO.
"""

import argparse
import collections
import pathlib
import re
import sys

REPO = pathlib.Path(__file__).resolve().parent.parent
POSTS = REPO / "_posts"

# Pares validos por idioma. A categoria precisa bater com o idioma do post.
CATEGORIAS = {
    "pt": {"Engenharia de Transportes", "Geoprocessamento", "Planejamento Urbano", "Geral"},
    "en": {"Transport Engineering", "Geoprocessing", "Urban Planning", "General"},
    "es": {"Ingeniería de Transporte", "Geoprocesamiento", "Planificación Urbana", "General"},
    "fr": {"Ingénierie des transports", "Géomatique", "Urbanisme", "Général"},
    "zh": {"交通运输工程", "地理信息处理", "城市规划", "综合"},
}

# Prints de tela numerados: /assets/images/posts/<conjunto>/<n>.<ext>, gravados
# pelo bin/add-post-images.py. O marcador e a forma crua, antes do --apply.
PRINT_REF = re.compile(r"!\[[^\]]*\]\(/assets/images/posts/([^/)]+)/(\d+)\.\w+\)")
PRINT_MARKER = re.compile(r"\[\[\s*(?:print|img|imagem)\s+\d+\s*:", re.I)

# Marcas de texto gerado que a skill site-content proibe explicitamente.
TELLS_COMUM = [
    (re.compile(r"—"),
     "em dash no corpo (regra: zero; use dois-pontos, virgula, parenteses ou quebre a frase)"),
    (re.compile(r"^# ", re.M),
     "H1 no corpo (o title do frontmatter ja e o H1)"),
]

TELLS_IDIOMA = {
    "pt": [
        (re.compile(r"\b(poderos[ao]s?|robust[ao]s?|intuitiv[ao]s?|revolucionári[ao]s?|inovador(?:a|as|es)?)\b", re.I),
         "adjetivo batido sem prova concreta"),
        (re.compile(r"O futuro (já )?chegou|jornada incrível|virada de chave", re.I),
         "tom publicitario / grandiosidade artificial"),
    ],
    "en": [
        (re.compile(r"\b(game[- ]?chang\w+|cutting[- ]edge|revolutionary|powerful|robust|intuitive)\b", re.I),
         "adjetivo batido sem prova concreta (EN)"),
    ],
    "es": [
        (re.compile(r"\b(poderos[ao]s?|robust[ao]s?|intuitiv[ao]s?|revolucionari[ao]s?|innovador(?:a|as|es)?)\b", re.I),
         "adjetivo batido sem prova concreta (ES)"),
    ],
    "fr": [
        (re.compile(r"\b(puissante?s?|robustes?|intuiti(?:f|ve)s?|r[eé]volutionnaires?|innovante?s?)\b", re.I),
         "adjetivo batido sem prova concreta (FR)"),
    ],
    "zh": [
        (re.compile(r"强大|革命性|颠覆性|划时代|稳健|直观易用|赋能"),
         "adjetivo batido sem prova concreta (ZH)"),
    ],
}
TELLS = TELLS_COMUM + [t for ts in TELLS_IDIOMA.values() for t in ts]

CORTE_BINARIO = "2026-09-27"
CORTE_DESCRIPTION = "2026-11-29"
BINARIOS_POR_IDIOMA = {
    "pt": [
        (re.compile(r"(?<!mas )\b(não (é )?(apenas|somente|só)|não é sobre)\b", re.I),
         "estrutura binaria 'Não é apenas/sobre X' (proibida)"),
        (re.compile(r"\b(?:não se trata de)\b", re.I),
         "estrutura binaria 'não se trata de X' (proibida)"),
    ],
    "en": [
        (re.compile(r"\b(?:not (just|about))\b", re.I),
         "estrutura binaria 'not just/about X' (proibida)"),
    ],
    "es": [
        (re.compile(r"(?<!pero )\b(no (?:es )?(?:solo|sólo|solamente)|no se trata de)\b", re.I),
         "estrutura binaria 'no es solo/se trata de X' (proibida)"),
    ],
    "fr": [
        (re.compile(r"\b(?:ce n['’]est pas seulement|il ne s['’]agit pas de|pas seulement\b[^.!?\n]*?\bmais)\b", re.I),
         "estrutura binaria 'ce n\'est pas seulement / pas seulement ... mais' (proibida)"),
    ],
    "zh": [
        (re.compile(r"不(?:仅仅|仅|只|单单)是|并非(?:仅仅|只是)|不是关于|无关乎"),
         "estrutura binaria '不仅仅是 X' (proibida)"),
    ],
}
BINARIOS = [b for bs in BINARIOS_POR_IDIOMA.values() for b in bs]

CASOS_BINARIO = [
    ("pt", "Não é apenas para isso", True),
    ("pt", "Não apenas isso", True),
    ("pt", "mas não só", False),
    ("pt", "Não é somente isso", True),
    ("pt", "Não é só isso", True),
    ("pt", "Não é sobre isso", True),
    ("pt", "não se trata de isso", True),
    ("pt", "Isso não é verdade", False),
    ("en", "Not just this", True),
    ("en", "Not about it", True),
    ("en", "Not exactly", False),
    ("es", "No es solo para eso", True),
    ("es", "No es sólo eso", True),
    ("es", "No es solamente eso", True),
    ("es", "No solo eso", True),
    ("es", "No se trata de eso", True),
    ("es", "pero no solo", False),
    ("es", "Eso no es verdad", False),
    ("fr", "Ce n'est pas seulement un outil", True),
    ("fr", "Ce n’est pas seulement un outil", True),
    ("fr", "Il ne s'agit pas de cela", True),
    ("fr", "Il ne s’agit pas de cela", True),
    ("fr", "Pas seulement pour les experts, mais aussi pour tous", True),
    ("fr", "Ce n'est pas vrai", False),
    ("fr", "Il s'agit de cela", False),
    ("zh", "这不仅仅是一个工具", True),
    ("zh", "不只是这样", True),
    ("zh", "这不是真的", False),
    ("zh", "不仅如此", False),
]

for _lang, _caso, _esperado in CASOS_BINARIO:
    _bateu = any(rx.search(_caso) for rx, _ in BINARIOS_POR_IDIOMA[_lang])
    if _bateu != _esperado:
        raise RuntimeError(f"Erro no autoteste BINARIOS ({_lang}): '{_caso}' classificou como {_bateu} (esperado: {_esperado})")



def parse(texto):
    """Devolve (frontmatter dict, corpo, linha em que o corpo comeca)."""
    if not texto.startswith("---"):
        return {}, texto, 1
    partes = texto.split("---", 2)
    if len(partes) < 3:
        return {}, texto, 1
    bruto, corpo = partes[1], partes[2]
    fm = {}
    for linha in bruto.splitlines():
        if ":" in linha and not linha.startswith((" ", "\t", "#")):
            k, _, v = linha.partition(":")
            fm[k.strip()] = v.strip().strip("\"'")
    return fm, corpo, bruto.count("\n") + 2


def idiomas_ligados():
    """`languages:` do _config.yml (regex simples, sem dependencia de YAML)."""
    m = re.search(r"^languages:\s*\[([^\]]*)\]", (REPO / "_config.yml").read_text(), re.M)
    if not m:
        return ["pt", "en"]
    return [l.strip().strip("\"'") for l in m.group(1).split(",") if l.strip()]


def checar():
    erros, avisos = [], []
    arquivos = sorted(POSTS.glob("*.md"))
    if not arquivos:
        return [("_posts/", 0, "nenhum post encontrado")], []

    dados = {}
    grupos = collections.defaultdict(list)
    usadas = collections.defaultdict(set)  # conjunto de prints -> numeros citados
    for f in arquivos:
        fm, corpo, off = parse(f.read_text())
        dados[f] = (fm, corpo, off)
        ref = fm.get("ref")
        if ref:
            grupos[ref].append((f, fm))

    for f in arquivos:
        fm, corpo, off = dados[f]
        rel = f"_posts/{f.name}"

        def err(linha, msg):
            erros.append((rel, linha, msg))

        # --- frontmatter obrigatorio ---
        for campo in ("layout", "title", "lang", "ref", "category", "image"):
            if campo not in fm:
                err(1, f"frontmatter sem `{campo}:`")

        if "ref" in fm and not fm["ref"]:
            err(1, "campo `ref:` vazio")

        lang = fm.get("lang")
        if lang and lang not in ("pt", "en", "es", "fr", "zh"):
            err(1, f"lang invalido: {lang!r} (use pt, en, es, fr ou zh)")

        cat = fm.get("category")
        if cat and lang in CATEGORIAS and cat not in CATEGORIAS[lang]:
            err(1, f"categoria {cat!r} nao existe para lang={lang} "
                   f"(validas: {', '.join(sorted(CATEGORIAS[lang]))})")

        if lang and lang != "pt":
            if "permalink" not in fm:
                err(1, f"post {lang.upper()} sem `permalink:` (obrigatorio)")
            elif not fm["permalink"].startswith(f"/{lang}/"):
                err(1, f"`permalink:` de post {lang.upper()} deve comecar com '/{lang}/' (valor: {fm['permalink']!r})")

        if lang == "es" and not f.name.endswith("-es.md"):
            err(1, "arquivo de post ES deve terminar com '-es.md'")
        if lang == "fr" and not f.name.endswith("-fr.md"):
            err(1, "arquivo de post FR deve terminar com '-fr.md'")
        if lang == "zh" and not f.name.endswith("-zh.md"):
            err(1, "arquivo de post ZH deve terminar com '-zh.md'")
        if f.name.endswith("-es.md") and lang and lang != "es":
            err(1, f"arquivo com sufixo '-es.md' mas lang={lang!r}")
        if f.name.endswith("-fr.md") and lang and lang != "fr":
            err(1, f"arquivo com sufixo '-fr.md' mas lang={lang!r}")
        if f.name.endswith("-zh.md") and lang and lang != "zh":
            err(1, f"arquivo com sufixo '-zh.md' mas lang={lang!r}")

        # --- description ---
        desc = fm.get("description", "").strip()
        if "description" in fm and "—" in fm["description"]:
            err(1, "travessão em `description:` (proibido)")

        data_post = f.name[:10]
        if data_post >= CORTE_DESCRIPTION:
            if not desc:
                avisos.append((rel, 1, "post sem `description:` no frontmatter"))
            elif not (50 <= len(desc) <= 160):
                avisos.append((rel, 1, f"`description:` com {len(desc)} caracteres (esperado entre 50 e 160)"))

        # --- imagem declarada existe no disco ---
        img = fm.get("image")
        if img and not (REPO / img.lstrip("/")).exists():
            err(1, f"`image: {img}` nao existe no disco")
        capa = re.match(r"/assets/images/posts/([^/]+)/(\d+)\.\w+$", img or "")
        if capa:
            usadas[capa.group(1)].add(int(capa.group(2)))
        for m in re.finditer(r"!\[[^\]]*\]\((/assets/[^)]+)\)", corpo):
            if not (REPO / m.group(1).lstrip("/")).exists():
                err(off + corpo[:m.start()].count("\n"), f"imagem {m.group(1)} nao existe no disco")

        # --- prints de tela: marcador resolvido e sequencia na ordem de leitura ---
        for m in PRINT_MARKER.finditer(corpo):
            err(off + corpo[: m.start()].count("\n"),
                "marcador [[print N: ...]] nao resolvido "
                "(rode bin/add-post-images.py --slug <conjunto> --apply <post>)")

        for conjunto in {c for c, _ in PRINT_REF.findall(corpo)}:
            seq = [int(n) for c, n in PRINT_REF.findall(corpo) if c == conjunto]
            usadas[conjunto].update(seq)
            esperado = list(range(1, len(seq) + 1))
            if seq != esperado:
                err(1, f"prints de {conjunto}/ fora da sequencia: o texto usa "
                       f"{', '.join(map(str, seq))} e o padrao e "
                       f"{', '.join(map(str, esperado))}, na ordem de leitura")

        # --- marcas de texto gerado ---
        tells = TELLS_COMUM + TELLS_IDIOMA.get(lang, [])
        for rx, msg in tells:
            for m in rx.finditer(corpo):
                linha = off + corpo[: m.start()].count("\n")
                trecho = corpo[max(0, m.start() - 30): m.start() + 40].replace("\n", " ").strip()
                err(linha, f"{msg} → ...{trecho}...")

        # --- regra binarios ---
        data_post = f.name[:10]
        binarios = BINARIOS_POR_IDIOMA.get(lang, [])
        for rx, msg in binarios:
            for m in rx.finditer(corpo):
                linha = off + corpo[: m.start()].count("\n")
                trecho = corpo[max(0, m.start() - 30): m.start() + 40].replace("\n", " ").strip()
                if lang in ("es", "fr", "zh") or data_post >= CORTE_BINARIO:
                    err(linha, f"{msg} → ...{trecho}...")
                else:
                    avisos.append((rel, linha, f"{msg} → ...{trecho}..."))

    # --- grupos por ref: no maximo um post por idioma no grupo, todo grupo com um PT,
    #     e aviso quando falta no grupo um idioma ligado em `languages:` ---
    ligados = idiomas_ligados()
    for ref, membros in sorted(grupos.items()):
        por_idioma = collections.defaultdict(list)
        for f, fm in membros:
            l = fm.get("lang")
            if l:
                por_idioma[l].append(f.name)

        for l, nomes in sorted(por_idioma.items()):
            if len(nomes) > 1:
                for nome in nomes:
                    erros.append((f"_posts/{nome}", 1,
                                  f"mais de um post com lang={l} no grupo `ref: {ref}` ({', '.join(nomes)})"))

        if "pt" not in por_idioma:
            for f, _ in membros:
                erros.append((f"_posts/{f.name}", 1,
                              f"grupo `ref: {ref}` nao contem post em portugues (lang=pt)"))
        else:
            faltam = [l for l in ligados if l not in por_idioma]
            if faltam:
                pt = por_idioma["pt"][0]
                avisos.append((f"_posts/{pt}", 1,
                               f"grupo `ref: {ref}` sem versao em {', '.join(faltam)} "
                               f"(idiomas ligados: {', '.join(ligados)})"))

    # --- print importado que nenhum post cita (peso morto no repositorio) ---
    pastas = REPO / "assets" / "images" / "posts"
    for pasta in sorted(p for p in pastas.glob("*") if p.is_dir()):
        for arquivo in sorted(pasta.glob("*.*")):
            if arquivo.stem.isdigit() and int(arquivo.stem) not in usadas[pasta.name]:
                avisos.append((f"assets/images/posts/{pasta.name}/{arquivo.name}", 0,
                               "print na pasta que nenhum post referencia"))

    return erros, avisos


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--quiet", action="store_true", help="so imprime problemas")
    args = ap.parse_args()

    erros, avisos = checar()

    for rel, linha, msg in avisos:
        print(f"aviso  {rel}:{linha}: {msg}")
    for rel, linha, msg in erros:
        print(f"ERRO   {rel}:{linha}: {msg}")

    n = len(list(POSTS.glob("*.md")))
    if erros:
        print(f"\n{len(erros)} erro(s) em {n} posts. Gate REPROVADO.")
        return 1
    if not args.quiet:
        print(f"conteudo OK: {n} posts, 0 erros, {len(avisos)} aviso(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())

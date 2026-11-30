---
name: site-content
description: Use this skill when writing or editing any content for the dcamargo Jekyll site — including blog posts, portfolio pages, and any other page on the site. Covers Portuguese (primary) plus English, Spanish, French and Chinese (zh) versions. Use it whenever writing text for a new post, portfolio entry, section description, or page body, even if the user doesn't explicitly mention the skill.
---

# Site Content Writing — dcamargo.com.br

## Site Identity

Diego Camargo's personal site for a Civil/Transportation Engineer and educator at CEFET-MG. Content spans technical projects (GIS tools, Python scripts, data tools), urban mobility research, and educational work. The audience is professional peers, students, and the broader geospatial/transport community.

## Voice and Tone

- **Professional but human.** Write as an expert talking to a colleague, not a CV bullet point.
- **First-person implied.** The site belongs to Diego — writing reflects his perspective and experience.
- **Show the "why".** Always explain the motivation behind a project or post, not just the what.
- **Avoid marketing fluff.** No "revolutionary", "cutting-edge", "game-changing". Describe impact concretely.
- **Portuguese is primary.** Write PT first, then EN, ES, FR and ZH. All versions must be equivalent in quality, adapted rather than translated literally.

## Writing Style — What to Strictly Avoid

These rules apply to ALL content on the site (blog posts, portfolio pages, section descriptions):

- **No binary/cliché structures.** Never use "Não é sobre X. É sobre Y", "Não é sorte. É método.", "o que muda não é A, é B", "a diferença não está em A, está em B" or "não se trata de A, mas de B".
- **No generic opening hooks.** Do not start with "O que a maioria das pessoas não percebe é...", "Pouca gente sabe...", or "Aqui está o que ninguém está falando...".
- **No advertisement tone.** Avoid "A tecnologia está transformando o mundo...", "O futuro já chegou", or "Uma jornada incrível que está apenas começando."
- **No artificial grandeur.** Don't inflate ordinary steps into turning points: never write "Não foi apenas um projeto. Foi uma virada de chave" or "Não foi apenas uma reunião. Foi um marco."
- **No fluff or exaggeration.** Cut excessive adverbs, adjectives, and rhetorical dashes used for drama. Be direct.
- **Zero em dashes (`—`) in body text.** It is a classic AI tell (same rule as the `conteudo-universal` skill). Use a colon, parentheses, a comma, or split the sentence. In Chinese this includes the `——` (破折号): zero of it as well; use `：`, `，`, `（）` or split the sentence.
- **No repetition for padding.** Never restate the same idea with different words to fill space.
- **No clichéd adjectives** for tech things: avoid "poderoso", "robusto", "intuitivo" unless you can prove it concretely.

The test: read the text aloud. If it sounds like a radio ad, a LinkedIn post, or something an AI would generate unprompted — rewrite it.

## Variante e registro

- **Espanhol neutro latino-americano** (o público é a comunidade de QGIS e planejamento da América Latina): `tú`, sem voseo, sem `vosotros`; vocabulário sem regionalismo (`computadora`, não `ordenador`; `archivo`, `capa`, `complemento` para plugin QGIS, seguindo a tradução oficial do QGIS em espanhol).
- **Francês padrão**, `vous`; termos QGIS da tradução oficial francesa (`couche`, `extension`, `table attributaire`).
- **Chinês simplificado da China continental** (`zh`, `zh-CN`), registro técnico-divulgativo, sem coloquialismo de internet. Pontuação **de largura total** (`，。：；（）“”`). Não inserir espaço entre caractere chinês e texto latino ou números (o padrão continental atual não exige; manter consistente: sem espaço).
- Termos QGIS da tradução oficial zh-Hans do QGIS: `图层` (camada), `插件` (plugin), `属性表` (tabela de atributos), `坐标参考系`/`CRS`, `矢量`/`栅格`. Siglas técnicas (GTFS, OSM, IBGE, CRS, QGIS, OD/PA) ficam em latino; nome de órgão brasileiro sai em latino na primeira menção, com explicação curta em chinês entre parênteses.
- **Fonte da tradução é o PT** (primário); o EN serve de conferência de sentido. As regras de voz acima valem igual em ES, FR e ZH: zero em dash (em chinês, inclusive o `——`), nada de "não é X, é Y" e seus equivalentes (`no es solo X`, `no se trata de`, `ce n'est pas seulement`, `il ne s'agit pas de`, `不仅仅是 X，而是 Y`, `不只是`, `并非只是`, `不是关于`, `无关乎`), nada de adjetivo vazio (em chinês: `强大`, `革命性`, `颠覆性`, `划时代`, `稳健`, `直观易用`, `赋能`), tom sem propaganda. Adaptar, não traduzir literalmente.
- `description:` em chinês: 50 a 80 caracteres chineses, sem em dash nem `——`. O gate mede 50 a 160 caracteres; 50 ideogramas já são uma descrição completa.

## Text Formatting Rules

- `text-align: justify` on all body paragraphs (`p`) in both portfolio pages and blog posts.
- Line height: 1.6 (portfolio) or 1.8 (blog posts).
- Keep paragraphs focused: one idea per paragraph, 3–5 sentences max.
- Use `<strong>` for emphasis on key terms, not for decorative bold.

## Portfolio Pages

### Structure

Follow this order — don't skip sections:

1. **O Problema / The Problem** — What gap or pain point existed? Be specific. Avoid abstract statements.
2. **A Solução / The Solution** — How was it addressed? If there's an evolution over time, use the timeline component.
3. **Funcionalidades Principais / Key Features** — One `<p>` per feature, leading with `<strong>Feature name:</strong>`. No nested bullets inside the project-content div.
4. **Stack Tecnológica / Technology Stack** — Use `.tech-badge` spans, not a prose list.
5. **Impacto / Impact** — Concrete outcome: time saved, people reached, problems solved.

### Timeline Component (when project evolved over years)

```html
<div class="timeline-item">
    <div class="timeline-year">YEAR — Label</div>
    <p style="margin-bottom:0">Description here.</p>
</div>
```

Use only when there are ≥2 meaningful milestones. Group events from the same year into one item.

### Links at the End (optional)

```html
<div class="project-links">
    <a href="URL" target="_blank" class="btn primary-btn"><i class="fas fa-external-link-alt"></i> Label</a>
    <a href="URL" target="_blank" class="btn secondary-btn"><i class="fab fa-github"></i> Label</a>
</div>
```

### Header image (optional but recommended)

Place before `.project-content` div:
```html
<div class="project-image" style="text-align:center; margin-bottom: 2rem;">
    <img src="{{ '/assets/images/portfolio/IMAGE.webp' | relative_url }}" alt="Alt text" style="max-width:800px; width:100%; border-radius:12px; box-shadow: 0 10px 30px rgba(0,0,0,0.5);">
</div>
```

## Blog Posts

### Front Matter

PT post (`_posts/YYYY-MM-DD-slug.md`):

```yaml
---
layout: post
title: "Título do Post"
lang: pt
ref: slug-identifier                    # shared by every language version of this post
category: "Geoprocessamento"            # singular field, one category, PT name
---
```

EN post (`_posts/YYYY-MM-DD-slug-en.md`, same date, slug + `-en`):

```yaml
---
layout: post
title: "Post Title"
lang: en
ref: slug-identifier                    # same ref as the PT post
permalink: /en/YYYY/MM/DD/slug.html     # required for non-PT posts
category: "Geoprocessing"               # EN name of the same category
---
```

ES post (`_posts/YYYY-MM-DD-slug-es.md`):

```yaml
---
layout: post
title: "Título del post"
lang: es
ref: slug-identifier
permalink: /es/YYYY/MM/DD/slug.html
category: "Geoprocesamiento"
---
```

FR post (`_posts/YYYY-MM-DD-slug-fr.md`):

```yaml
---
layout: post
title: "Titre de l'article"
lang: fr
ref: slug-identifier
permalink: /fr/YYYY/MM/DD/slug.html
category: "Géomatique"
---
```

ZH post (`_posts/YYYY-MM-DD-slug-zh.md`, slug = the slug of the EN post's `permalink:`, ASCII, no pinyin or Chinese characters):

```yaml
---
layout: post
title: "文章标题"
lang: zh
ref: slug-identifier
permalink: /zh/YYYY/MM/DD/slug.html
category: "地理信息处理"
---
```

Rules:
- Never use plural `categories` — listings read `post.category`.
- Category names must match the language of the post. Existing sets (PT / EN / ES / FR / ZH): Engenharia de Transportes / Transport Engineering / Ingeniería de Transporte / Ingénierie des transports / 交通运输工程, Geoprocessamento / Geoprocessing / Geoprocesamiento / Géomatique / 地理信息处理, Planejamento Urbano / Urban Planning / Planificación Urbana / Urbanisme / 城市规划, Geral / General / General / Général / 综合.
- `ref:` groups the language versions of a post: every version declares the exact same `ref:` string, and the language switcher and hreflang tags find the counterpart through it (falling back to that language's blog index when it does not exist yet). The old `translation:` field is no longer used. Grouping is by `ref:` only, never by filename or slug.
- Non-PT posts need `permalink:` starting with `/<lang>/`, and ES/FR/ZH filenames end in `-es.md` / `-fr.md` / `-zh.md` (the `make test` gate checks this).
- Date comes from the filename; no `date:` field is used.
- Post URLs are date-based (`/:year/:month/:day/:title.html`, set in `_config.yml`); the category never appears in the path. Any cross-link between posts must use this date-based URL, never `/category/...`.

### Structure

- Open with a **hook** — one concrete sentence about what the post solves or reveals.
- Cover image goes **after the first paragraph**, not before it: `![Alt text](/assets/images/posts/FILE.webp)` on its own line, then a blank line before the next paragraph.
- Use `## H2` headings to break up sections. Keep them descriptive, not generic ("Como instalar" not "Instalação").
- End with a **call to action** or takeaway — what should the reader do or think next?
- For EN, ES, FR and ZH posts: keep the same structure as PT but adapt idioms; don't translate literally.

## Language Versions

Every piece of PT content gets an EN, an ES, a FR and a ZH version.

Every PT portfolio page at `portfolio/NAME.html` must have matching versions at `en/portfolio/NAME.html`, `es/portfolio/NAME.html`, `fr/portfolio/NAME.html` and `zh/portfolio/NAME.html` with:
- `lang: en` / `lang: es` / `lang: fr` / `lang: zh` in front matter
- Equivalent content, not word-for-word translation
- Internal links carrying the language prefix (`/es/portfolio/...`)
- Correct terminology for the language (see "Terminology" below)

Every PT blog post at `_posts/DATE-NAME.md` must have versions at `_posts/DATE-NAME-en.md`, `_posts/DATE-NAME-es.md`, `_posts/DATE-NAME-fr.md` and `_posts/DATE-NAME-zh.md` (ZH uses the EN slug in the filename and permalink), all sharing the same `ref:`.

## Terminology

| PT | EN (correct) | ES | FR | ZH |
|---|---|---|---|---|
| Curso Técnico em Trânsito | Traffic Operations Technical Program | Curso Técnico en Tránsito | Formation technique en exploitation de la circulation | 交通运营技术课程 |
| Curso Técnico em Estradas | Road Building Technical Program | Curso Técnico en Carreteras | Formation technique en construction routière | 道路建设技术课程 |
| EPTNM | Secondary-Level Technical Education (EPTNM) | Educación Técnica de Nivel Medio (EPTNM) | Enseignement technique de niveau secondaire (EPTNM) | 中等职业技术教育（EPTNM） |
| Ensino Médio | Secondary education | Educación media | Enseignement secondaire (lycée) | 高中教育 |
| Bimestre | Quarter (academic quarter) | Bimestre (período académico) | Bimestre (période scolaire) | 学段（两个月的教学周期） |
| Mapa de Turma | Class map (grade/attendance spreadsheet) | Planilla de clase (calificaciones/asistencia) | Tableau de classe (notes/assiduité) | 班级表（成绩/考勤表） |
| SIGAA | SIGAA (institutional academic system) | SIGAA (sistema académico institucional) | SIGAA (système académique de l'établissement) | SIGAA（学校教务系统） |
| CEFET-MG | CEFET-MG (Federal Center for Technological Education of Minas Gerais) | CEFET-MG (Centro Federal de Educación Tecnológica de Minas Gerais) | CEFET-MG (Centre fédéral d'éducation technologique du Minas Gerais) | CEFET-MG（米纳斯吉拉斯联邦技术教育中心） |
| Plugin (QGIS) | Plugin | Complemento | Extension | 插件 |
| Camada | Layer | Capa | Couche | 图层 |
| Tabela de atributos | Attribute table | Tabla de atributos | Table attributaire | 属性表 |

## Portfolio Index Cards

When adding a project to `portfolio/index.html` and its `en/`, `es/`, `fr/` and `zh/` counterparts, always wrap in an `<a>` tag so the card is clickable. Use the same cover image in both the card and the project page.

```html
<a href="{{ '/portfolio/NAME.html' | relative_url }}" style="text-decoration: none; color: inherit; display: block;">
    <div class="portfolio-item">
        <div class="portfolio-bg" style="background-image: url('IMAGE_URL');"></div>
        <div class="portfolio-content">
            <h3>Project Title</h3>
            <span class="portfolio-category">Category</span>
        </div>
    </div>
</a>
```

Also add to `index.html` (PT) and `en/index.html`, `es/index.html`, `fr/index.html`, `zh/index.html` main page portfolio grid — replace a placeholder card, keeping the grid at 3 items.

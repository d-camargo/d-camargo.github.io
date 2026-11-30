# CLAUDE.md

> **This file (`GEMINI.md`) is the single source of truth for this repo's rules.**
> `CLAUDE.md` and `AGENTS.md` are relative symlinks pointing here. **Always edit
> `GEMINI.md`** — `agy` (Antigravity) does not follow symlinks and only reads a
> real file, and Claude Code's Edit tool refuses to write through a symlink.
> Measured 2026-08-10.

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

```bash
# Serve locally with live reload (http://localhost:4000)
./serve.sh

# Build only, output to _site/
./serve.sh --build

# Verification gate — content lint + unit tests + build, via the target the Hermes engine looks for
make test

# Content lint alone (instant, no container)
bin/check-content.py

# Test IndexNow locally (dry-run)
bin/indexnow.py manifest --site _site --out /tmp/m.json && bin/indexnow.py submit --manifest /tmp/m.json --site _site --dry-run

# Generate a post cover image (see Images below)
bin/gen-post-image.py --slug <slug> --prompt "<subject>" [--n 3]

# Import numbered screenshots for the body of a post (see Screenshots below)
bin/add-post-images.py --slug <set> --from-cache <n>   # or 1=<file> 2=<file> ...
bin/add-post-images.py --slug <set> --apply _posts/<post>.md
```

`make test` is the project's verification gate, and it runs three independent checks:

- **`bin/check-content.py`** turns the mechanical half of the `site-content` skill into a
  real check: em dashes in body text (the rule is zero), forbidden binary structures
  ("Não é apenas X", "não se trata de X", "not just/about", "no es solo/no se trata de",
  "ce n'est pas seulement / pas seulement ... mais / il ne s'agit pas de",
  "不仅仅是 X" / "不只是" / "不是关于" / "无关乎" — error on ES, FR, and ZH,
  and on PT/EN from 2026-09-27 onwards; warning on earlier posts; ZH patterns match without `\b`
  word boundaries due to unspaced text), unproven adjectives per language (poderoso/robusto/intuitivo,
  game-changer/cutting-edge, 强大/颠覆性/赋能 without `\b`, etc.), advertising
  tone, `#` H1 in the body, incomplete frontmatter (`layout`, `title`, `lang`, `ref`,
  `category`, `image`; empty `ref:` is an error), missing `description:` or length outside 50
  to 160 characters (warning on posts from 2026-11-29 onwards), em dashes in `description:`
  (error on any post), invalid `lang` (must be `pt`, `en`, `es`, `fr`,
  or `zh`), a category that does not exist for the post's language, a non-PT post without
  `permalink:` or with one not starting with `/<lang>/`, filename convention violations for
  ES (`*-es.md`), FR (`*-fr.md`), and ZH (`*-zh.md`), `ref:` grouping rules (at most one post per language in
  a group, every group must contain a PT post, and warning if a group lacks a version for any
  language active in `languages:` in `_config.yml`), images referenced but absent from disk,
  an unresolved `[[print N: ...]]` marker, and a numbered screenshot set used out of
  sequence. Note that post grouping across languages is checked strictly through `ref:`,
  **not** filename or slug — several pairs use translated slugs (`oficial`/`official`,
  `demanda`/`demand`), so slug identity across languages is not reliable.
- **`unit`** (`python3 -m unittest discover -s bin -p 'test_*.py'`), which runs the unit
  tests for `bin/indexnow.py`.
- **`jekyll build`**, which exits non-zero on a Liquid error, invalid frontmatter or a
  missing include.

It exists because the Hermes engine (`planexec.py`) looks for a `test:` Makefile target to
decide whether a project has a gate at all; without it `run_tests` returns `None` and the
review approves on the reviewing model's word alone — on a repo that publishes straight to
production. Run it before any push.

`serve.sh` runs Jekyll inside a `ruby:3.3` podman container, because the VPS has no Ruby and no root access to install one. Gems are installed into `vendor/bundle` on first run (gitignored); later runs reuse them. On a machine that does have Ruby installed, `bundle exec jekyll serve` works directly.

The server binds to `127.0.0.1` only. To view it from another machine, open an SSH tunnel from that machine:

```bash
ssh -L 4000:localhost:4000 -L 35729:localhost:35729 diego@<ip-da-vps>
```

then browse to `http://localhost:4000`. Port 35729 carries live reload.

`_config.yml` has an `exclude:` list keeping repo working files (`CLAUDE.md`, `GEMINI.md`, `AGENTS.md`, `Skills/`, `bin/`, `serve.sh`, `Makefile`, the Gemfiles) out of the published site — anything added at the repo root that is not site content must be added there too.

Deployment is fully automatic: pushing to the `gh-pages` branch triggers the GitHub Actions workflow (`.github/workflows/deploy-pages.yml`), which builds and deploys to GitHub Pages at `dcamargo.com.br`. **A push is a publication** — there is no staging step between `gh-pages` and the live professional site. Build clean (`make test`) before pushing.

**IndexNow**: The workflow includes an `indexnow` job that runs after `deploy` (`continue-on-error: true`, so an IndexNow issue never fails or breaks deployment) to immediately notify search engines supporting the IndexNow protocol (Bing, Yandex, Naver, Seznam) of newly added or modified URLs. The protocol verification key is located at the repository root (`<chave>.txt`, e.g. `de87788b09e56a1483e8a3c7bc60a76b.txt`); it is public by protocol design, not a secret, and must not be renamed or deleted. To avoid resubmitting unchanged pages, a manifest of URL hashes is persisted across workflow runs via `actions/cache` (`.indexnow/manifest.json`), saved only after a successful submission (HTTP 200 or 202). Unused caches expire after 7 days in GitHub Actions, which naturally triggers a full resubmission. A full resubmission can also be forced manually via `workflow_dispatch` with `reenvio_total: true`, or by deleting the `indexnow-manifest-*` caches in GitHub Actions. The Jekyll build was measured 100% deterministic on 2026-11-29; if any future template introduces content that varies on every build (`site.time`, etc.), it must be handled with stripping rules in `NORMALIZA` inside `bin/indexnow.py`. Note that Google does not participate in IndexNow; search indexing for Google continues via `sitemap.xml`.

## Two ways this repo gets worked on

Besides interactive Claude Code, this project is also driven from Discord through the
Hermes agent (channel `#d-camargo-github-io`), which runs a plan → run → review → push
pipeline via `~/.hermes/skills/planexec/scripts/planexec.py`. Two consequences for
anything written here:

- The executing engine is often **Gemini (`agy`), which does not read `.claude/skills/`**.
  The site's voice and post-structure rules live there (`site-content`,
  `blog-post-writer`), so content-writing steps must be tagged `[T03]` in the plan to
  route to a Claude engine. Everything an engine must know regardless of which one it is
  belongs in **this file**, not only in a skill.
- `planexec push` is the only sanctioned way to commit from that pipeline, and it
  publishes. See `~/.hermes/skills/proj-d-camargo-github-io/SKILL.md`.

Blog posts are written by a Discord team (research, writer, reviewer, then a "prepare
publication" step), with drafts kept under `.planexec/deep/` until that step; portfolio and
page changes keep using the plan → run → review → push flow above.

## Architecture

Jekyll 4.4 static site. No collections — content is either `_posts/` (Markdown) or plain HTML pages with YAML frontmatter.

**Layouts** (`_layouts/`):
- `default.html` — shared shell: navbar, ambient glow effects, footer, GTM/GA scripts. Localized via `_data/i18n.yml`: navigation links, footer texts, and the language switcher (which loops over `site.languages` and links to counterparts via `_includes/lang-urls.html`). Includes `_includes/hreflang.html` for SEO alternate tags.
- `post.html` — wraps `default`, adds post header with localized date formatting and a back-to-blog button via `_data/i18n.yml`.

**Multilingual structure**: The site supports five languages: Portuguese (`pt`), English (`en`), Spanish (`es`), French (`fr`), and Chinese (`zh`).

| Page / Section | PT (root) | EN (`/en/`) | ES (`/es/`) | FR (`/fr/`) | ZH (`/zh/`) |
|---|---|---|---|---|---|
| Home | `/` | `/en/` | `/es/` | `/fr/` | `/zh/` |
| Blog index | `/blog/` (`/blog/index.html`) | `/en/blog/` (`/en/blog/index.html`) | `/es/blog/` (`/es/blog/index.html`) | `/fr/blog/` (`/fr/blog/index.html`) | `/zh/blog/` (`/zh/blog/index.html`) |
| Portfolio | `/portfolio/` | `/en/portfolio/` | `/es/portfolio/` | `/fr/portfolio/` | `/zh/portfolio/` |
| Currículo / Resume / CV | `/curriculo/curriculo.html` | `/en/curriculo/curriculo.html` | `/es/curriculo/curriculo.html` | `/fr/curriculo/curriculo.html` | `/zh/curriculo/curriculo.html` |

Blog listings include `_includes/blog-index.html`, which filters posts by language (`site.posts | where: "lang", lang`). Card summaries use `truncatewords: 20` for alphabetic languages, but switch to character-based `truncate: 60` for Chinese (`lang == 'zh'`) because Chinese text has no spaces separating words.

**Role of `_data/i18n.yml` and `languages:`**:
- `_data/i18n.yml` is the central dictionary for UI strings, navigation labels, footer texts, blog headings/messages, date formatting patterns (`date_format`), and month names (`months`), as well as language metadata (`html_lang`, `hreflang`, `og_locale`, `label`, `name`, `prefix`, `home`, `blog_url`).
- `languages:` in `_config.yml` (e.g. `languages: [pt, en]`) declares which languages are currently active on the site. The navbar language switcher only displays active languages; `hreflang.html` only outputs links for active languages with existing translations; and `bin/check-content.py` issues a warning when a `ref:` group is missing a translation in any active language. This allows drafting content in new languages (such as ES, FR, or ZH) before activating them site-wide.
- **Language fallback meta descriptions (`defaults:` in `_config.yml`)**: `site.description` remains Portuguese (`Engenheiro Civil e Professor`). To prevent non-Portuguese pages without an explicit `description:` in frontmatter from inheriting Portuguese metadata via `jekyll-seo-tag`, `_config.yml` defines `defaults:` scoped by folder path (`en`, `es`, `fr`, `zh`) with `type: pages`. Posts reside in `_posts/` and fall back to their own localized excerpt instead. This serves as a language-matched safety net for static pages.
- **Open Graph locale (`og:locale` and `og:locale:alternate`)**: Configured jointly between `_config.yml` and `_data/i18n.yml`. In `_config.yml`, `defaults:` sets `locale:` per language for both static pages (scoped by `path:` `en`, `es`, `fr`, `zh`) and posts (scoped by `path:` `_posts/*-<lang>.md`), while PT defaults to `pt_BR`; `jekyll-seo-tag` consumes this to emit the canonical `og:locale`. In lockstep, `_data/i18n.yml` defines `og_locale` (`pt_BR`, `en_US`, `es_LA`, `fr_FR`, `zh_CN`) for each language — the two settings work together. `_includes/hreflang.html` pairs with this to emit `<meta property="og:locale:alternate">` tags for every active language in `site.languages` with an available version, excluding the current page's own locale.

**Post frontmatter**:
```yaml
---
layout: post
title: "Post Title"
lang: pt                    # 'pt', 'en', 'es', 'fr', or 'zh'
ref: slug-identifier        # shared identifier linking all translations of this post
category: "Geoprocessamento"  # singular field, one category per post
permalink: /en/YYYY/MM/DD/slug.html   # required for non-PT posts (must start with /<lang>/)
math: true                  # opcional; carrega MathJax naquela pagina. Sintaxe kramdown: $$...$$ (inline e display), nunca $...$
---
```

Translations across languages are grouped by `ref:` (which replaces the old `translation:` field). All language versions of an article declare the exact same `ref:` string. The language switcher and hreflang include (`_includes/lang-urls.html`) dynamically resolve the translation in each target language using `site.posts | where: "ref", page.ref | where: "lang", target`, falling back to that language's blog index if an article has not yet been translated.
Note that post grouping across languages is checked strictly through `ref:`, **not** filename or slug — several pairs use translated slugs (`oficial`/`official`, `demanda`/`demand`), so slug identity across languages is not reliable.

**Categories**: Each post declares a single `category` (singular field — the blog listings read `post.category`; do not use a plural `categories` list). The blog index builds an interactive filter bar from the distinct categories and shows a gold badge on each card. Posts with no `category` fall back to the language's default category in `_data/i18n.yml` (`Geral` / `General` / `Général` / `综合`). Categories must be language-matched to the post:

| PT | EN | ES | FR | ZH |
|---|---|---|---|---|
| Engenharia de Transportes | Transport Engineering | Ingeniería de Transporte | Ingénierie des transports | 交通运输工程 |
| Geoprocessamento | Geoprocessing | Geoprocesamiento | Géomatique | 地理信息处理 |
| Planejamento Urbano | Urban Planning | Planificación Urbana | Urbanisme | 城市规划 |
| Geral | General | General | Général | 综合 |

Note: `category` no longer appears in post URLs. `_config.yml` sets `permalink: /:year/:month/:day/:title.html`, so PT posts resolve to `/2026/06/24/slug.html` (non-PT posts keep their explicit `/<lang>/...` permalink). This replaced the Jekyll default `/:categories/...`, which put the category in the path — a single-word category like `geoprocessamento` was then being rewritten into a subdomain (`geoprocessamento.dcamargo.com.br`) by the domain's URL forwarding, 404ing the page. Links are generated via `post.url`, so listings and nav follow automatically. Old URLs indexed under previous permalinks or categories (e.g. `"/engenharia de transportes/2026/05/21/plugin-desire-lines-oficial-qgis.html"`) are redirected using `jekyll-redirect-from` via `redirect_from:` in the target post's frontmatter. The plugin generates redirect stubs pointing to the canonical URL, and `jekyll-sitemap` excludes these redirect pages automatically from `sitemap.xml`.

**File naming and permalinks**:
- Portuguese: `YYYY-MM-DD-slug.md` (no suffix; resolves via the default date permalink).
- English: `YYYY-MM-DD-slug-en.md` with explicit `permalink: /en/YYYY/MM/DD/slug.html`.
- Spanish: `YYYY-MM-DD-slug-es.md` with explicit `permalink: /es/YYYY/MM/DD/slug.html`.
- French: `YYYY-MM-DD-slug-fr.md` with explicit `permalink: /fr/YYYY/MM/DD/slug.html`.
- Chinese: `YYYY-MM-DD-slug-zh.md` with explicit `permalink: /zh/YYYY/MM/DD/slug.html` (slug matches the English slug).

Every version of a post shares the same date and the same `ref:` in frontmatter. The gate enforces the `-es.md`, `-fr.md`, and `-zh.md` filename suffixes, the matching `lang:`, and the `/<lang>/` prefix in permalinks.

**Design system** (all in `assets/css/style.css`):
- Dark theme: `--bg-main: #0a0a0c`, `--accent: #d4af37` (metallic gold)
- Fonts: `'Cinzel'` (display headings) + `'Montserrat'` (body)
- CSS custom properties used throughout — never hard-code colors or fonts that conflict with these variables.

**Portfolio pages** (`portfolio/` and `en/portfolio/`) are plain HTML files using `layout: default`. Each page is self-contained with its own `<style>` block; there is no shared portfolio template.

**Images**: Post images go in `assets/images/posts/`; portfolio images go in `assets/images/portfolio/`.

Post cover images are generated at authoring time by `bin/gen-post-image.py` and committed as static assets — the Jekyll build never calls the API, so builds stay free, deterministic and secret-free. The script calls the Gemini image API (`gemini-3.1-flash-image`, "Nano Banana 2", by default), applies a fixed house-style prompt derived from the design system, and writes a resized WebP capped at 200KB. Generated images carry an invisible SynthID watermark.

The API key lives in `~/.config/dcamargo/gemini.env` (mode 600, outside the repo); `GEMINI_API_KEY` in the environment overrides it. **Image models have no free tier** — the key's Google Cloud project must have billing enabled, otherwise every call returns HTTP 429 with `free_tier_requests, limit: 0`. A Google AI Pro subscription does not by itself grant API access (its benefits apply to the AI Studio web interface), but it does entitle the account to $10/month in Google Cloud credits via the Google Developer Program, activated manually at google.dev, which the API usage draws from.

Without billing there is a manual route that stays within the subscription: `--print-prompt` emits the full house-style prompt to paste into the Gemini app, AI Studio or Antigravity, and `--from-file <path>` imports the downloaded image through the same WebP normalisation. Do not attempt to reuse the Antigravity OAuth token in `~/.gemini/` as an API credential — it is not one.

Posts should carry an `image:` frontmatter field pointing at the cover; `jekyll-seo-tag` turns it into `og:image`. All language versions of a post share one image file.

**Screenshots in the body** (posts about the QGIS plugins, mostly) are a separate thing from the cover and follow their own convention, enforced by `bin/check-content.py`:

- They live in a **subfolder per post**, named after the post's subject and a sequence number: `assets/images/posts/sigbus01/`. All language versions of the post share the same folder.
- Inside the folder they are **numbered `1.webp`, `2.webp`, `3.webp`…**, and the post's body references them **in that order, starting at 1, with no gaps**. Image 3 in the folder is the third image the reader meets. Older sets are `.png`; new ones are WebP.
- Diego sends the screenshots as **Discord attachments**, which the Hermes agent caches under `~/.hermes/cache/images/` with hash names (`img_<hash>.png`) that carry no order. The number therefore comes from him, not from the filename.

The workflow has two steps. First import. Attachments are cached in the order they were attached to the Discord message, so when that is the intended order all it takes is the count:

```bash
bin/add-post-images.py --slug sigbus02 --from-cache 3
```

The script prints which file became which number, with each file's age, so the mapping can be checked before anything else happens. Add `--start 4` to append to a set that already exists.

**The Hermes image cache is a single global directory** — one pile for every channel and every topic. Working inside a per-post Discord topic does not isolate it. Since 2026-08-03 the Hermes side stamps the origin into the filename (`img_<channel>_<topic>_<uuid>.png`, patch C32 in the brain repo), so the right call inside a post's topic is to filter by it:

```bash
bin/add-post-images.py --slug sigbus02 --from-cache 3 --marca "<topic name>"
```

Without `--marca`, `--from-cache` takes the most recent files from the whole pile, and an image sent minutes earlier in another channel lands in the post silently — the wrong image under the right number. The script also flags any file more than 15 minutes apart from the previous one, since attachments of one message are written seconds apart, and it always prints which file became which number: read that mapping before moving on. Attachments cached before 2026-08-03 carry no stamp; those need `--from-cache` without `--marca`, or the explicit `N=<file>` form.

When the order differs, give each number explicitly instead:

```bash
bin/add-post-images.py --slug sigbus02 \
    1=~/.hermes/cache/images/img_a1b2.png \
    2=~/.hermes/cache/images/img_c3d4.png
```

The script resizes to 1600px wide and writes WebP, trying lossless first and falling back to a quality ladder only when the file would exceed 300KB — screenshots carry interface text, where compression artefacts show up early. It refuses to overwrite an existing number without `--force`.

Second, in the draft, each image is marked **at the exact point in the text where it belongs**:

```markdown
[[print 2: alt text describing the screen]]
```

and `--apply` swaps every marker for the real markdown link, once per language:

```bash
bin/add-post-images.py --slug sigbus02 --apply _posts/2026-08-05-post.md
bin/add-post-images.py --slug sigbus02 --apply _posts/2026-08-05-post-en.md
```

Markers out of sequence (`2, 1`, a repeat, a gap) abort the run and write nothing. Images already resolved by an earlier `--apply` count in that sequence, so a second batch added with `--start` is marked `[[print 4: ...]]` onwards, not renumbered from 1. An unresolved `[[print N: ...]]` marker left in a post is a gate error, so a marker can never reach production as raw text. A numbered file no post references is a gate warning.

## Skills

Project skills are located exclusively in `.claude/skills/<nome>/SKILL.md`:
- `site-content` — voz e tom
- `blog-post-writer` — estrutura e gravação do post


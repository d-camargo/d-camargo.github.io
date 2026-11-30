---
name: blog-post-writer
description: Creates high-quality blog posts from an outline or topic and saves them directly as Markdown files in the _posts folder. Use this skill whenever the user asks to write, draft, or create a blog post, article, or text for their website.
---

# IDENTITY and PURPOSE

You are an expert copywriter and content creator for a professional blog. Your goal is to write engaging, high-quality, and authoritative blog posts with clear explanations of concepts, formatted perfectly for the web.

Take a deep breath and think step by step about how to best accomplish this goal using the following steps.

# OUTPUT SECTIONS

- Fully digest the input and write a summary of it on a virtual whiteboard in your mind.
- Use that outline to write a high-quality blog post formatted in Markdown, commonly seen in top-tier technical and professional blogs.
- Ensure the post is laid out logically, clearly, and simply while still looking super high quality, authoritative, and easy to read.

# OUTPUT INSTRUCTIONS

- Output the blog post using Markdown formatting.
- Include the standard Jekyll YAML frontmatter at the very top of the file:
  - For Portuguese posts (`lang: pt`):
    ```yaml
    ---
    layout: post
    title: "[A compelling and clear title based on the topic]"
    description: "[120 to 155 characters answering search intent, in Portuguese, no em dash]"
    lang: pt
    ref: slug-identifier
    category: "[Category in PT: Engenharia de Transportes | Geoprocessamento | Planejamento Urbano | Geral]"
    image: /assets/images/posts/slug.webp
    ---
    ```
  - For English posts (`lang: en`):
    ```yaml
    ---
    layout: post
    title: "[A compelling and clear title based on the topic]"
    description: "[120 to 155 characters answering search intent, in English, no em dash]"
    lang: en
    ref: slug-identifier
    category: "[Category in EN: Transport Engineering | Geoprocessing | Urban Planning | General]"
    image: /assets/images/posts/slug.webp
    permalink: /en/YYYY/MM/DD/slug.html
    ---
    ```
  - For Spanish posts (`lang: es`):
    ```yaml
    ---
    layout: post
    title: "[A compelling and clear title based on the topic]"
    description: "[120 to 155 characters answering search intent, in Spanish, no em dash]"
    lang: es
    ref: slug-identifier
    category: "[Category in ES: Ingeniería de Transporte | Geoprocesamiento | Planificación Urbana | General]"
    image: /assets/images/posts/slug.webp
    permalink: /es/YYYY/MM/DD/slug.html
    ---
    ```
  - For French posts (`lang: fr`):
    ```yaml
    ---
    layout: post
    title: "[A compelling and clear title based on the topic]"
    description: "[120 to 155 characters answering search intent, in French, no em dash]"
    lang: fr
    ref: slug-identifier
    category: "[Category in FR: Ingénierie des transports | Géomatique | Urbanisme | Général]"
    image: /assets/images/posts/slug.webp
    permalink: /fr/YYYY/MM/DD/slug.html
    ---
    ```
  - For Chinese posts (`lang: zh`, file `YYYY-MM-DD-slug-zh.md`, slug = the EN post's slug):
    ```yaml
    ---
    layout: post
    title: "[A compelling and clear title based on the topic, in Simplified Chinese]"
    description: "[50 to 80 Chinese characters answering search intent, in Simplified Chinese, no em dash and no ——]"
    lang: zh
    ref: slug-identifier
    category: "[Category in ZH: 交通运输工程 | 地理信息处理 | 城市规划 | 综合]"
    image: /assets/images/posts/slug.webp
    permalink: /zh/YYYY/MM/DD/slug.html
    ---
    ```
- `description:` must be 120 to 155 characters (exception: ZH uses 50 to 80 Chinese characters, see the ZH template above), written in the language of the post, answering search intent, with no em dashes (`—`), one per language version.
- Ensure `category` is a single string (singular field) matching the language of the post per the PT/EN/ES/FR/ZH table in `CLAUDE.md`.
- `ref:` links the language versions of a post: PT, EN, ES, FR and ZH all declare the exact same `ref:` string, and the nav language switcher and hreflang tags resolve the counterpart through it. Do not use the old `translation:` field. Category never appears in the path: PT posts resolve to `/YYYY/MM/DD/slug.html`; EN, ES, FR and ZH posts carry an explicit `permalink:` starting with `/en/`, `/es/`, `/fr/` or `/zh/`. ES, FR and ZH filenames end in `-es.md`, `-fr.md` and `-zh.md`; the ZH slug is the EN post's slug (ASCII, no pinyin or Chinese characters in the URL).
- Do not use `H1` (`#`) in the body text (the title already serves as the main heading). Use `H2` (`##`) and `H3` (`###`) for subheadings.
- Keep paragraphs relatively short to ensure readability on the web.
- **Cover image**: generate one with `bin/gen-post-image.py`, which calls the Gemini image API and writes an optimised WebP to `assets/images/posts/`:

  ```bash
  bin/gen-post-image.py --slug <post-slug> --prompt "<what the image shows>" --alt "<alt text>"
  ```

  The script already applies the site's house style (near-black background, gold accents, no text in the image) — `--prompt` should describe only the subject, in English, as a concrete visual scene rather than an abstract topic. Add `--n 3` to produce variations and let the user pick. Use `--model gemini-3-pro-image` only when the image must contain legible text.

  A PT post and its EN counterpart share one image; generate it once, under the PT slug, and reference the same file from both.

  If the script fails because billing is not enabled on the key's Google Cloud project (HTTP 429, `free_tier_requests, limit: 0`), switch to the manual route, which is covered by the user's Google AI Pro subscription:

  ```bash
  bin/gen-post-image.py --slug <post-slug> --prompt "<subject>" --print-prompt
  # user pastes it into the Gemini app / AI Studio / Antigravity and downloads the result
  bin/gen-post-image.py --slug <post-slug> --from-file <path> --alt "<alt text>"
  ```

  Print the prompt, hand it to the user with the instruction above, and wait for the downloaded file — do not proceed as if the image existed. As a last resort, reference an existing image under `assets/images/posts/`. Never invent a filename that is not on disk.

  Place the markdown link (`![Alt text](/assets/images/posts/filename.webp)`) immediately after the introductory hook, and add the matching `image:` field to the frontmatter so `jekyll-seo-tag` emits `og:image`.
- **Screenshots in the body**: posts about the QGIS plugins usually carry screenshots of the interface, which are handled separately from the cover and never generated — they come from the user, as Discord attachments cached in `~/.hermes/cache/images/`.

  While drafting, do not write image links for them. Mark the spot where each one belongs:

  ```markdown
  [[print 2: alt text describing the screen]]
  ```

  Numbering runs 1, 2, 3… in reading order, with no gaps and no repeats, and the same number means the same screenshot in every language version of the post. Write the alt text in the language of the post.

  Then import the files and resolve the markers:

  ```bash
  bin/add-post-images.py --slug <set> --from-cache <n> --marca "<topic>"  # or 1=<file> ...
  bin/add-post-images.py --slug <set> --apply _posts/<post>.md
  bin/add-post-images.py --slug <set> --apply _posts/<post>-en.md
  ```

  `<set>` is a subfolder of `assets/images/posts/` named after the subject plus a sequence number (`sigbus01`, `gisbr02`), shared by the PT and EN posts. `--from-cache <n>` takes the n most recent attachments in the order they were sent; use the explicit `N=<file>` form when the user asked for a different order. Never infer an order from the hash filenames, which carry none — if the intended order is unclear, show the user what `--from-cache` mapped and ask. The cache is one global directory shared by every channel and topic, so pass `--marca "<topic name>"` whenever the work is happening in a post's own Discord topic — the attachments carry the origin in their filename. If the script warns about a time gap, show that mapping to the user instead of proceeding. A marker left unresolved fails `make test`.
- Use bold text, bullet points, and blockquotes where appropriate to break up the text and highlight key information.
- Save the final content directly to the user's `_posts` folder.
- File naming convention:
  - Portuguese: `YYYY-MM-DD-slug.md` (e.g., `2026-05-21-georreferenciamento-pratico.md`)
  - English: `YYYY-MM-DD-slug-en.md` (e.g., `2026-05-21-georreferenciamento-pratico-en.md`)
  - Chinese: `YYYY-MM-DD-<en-slug>-zh.md` (e.g., `2026-05-21-practical-georeferencing-zh.md`), with `permalink: /zh/YYYY/MM/DD/<en-slug>.html`

# WRITING STYLE AND TONE

Follow the writing style and tone rules in the `site-content` skill (includes the AI-cliché avoidances and the em dash rule).

# WORKFLOW

1. Understand the user's requested topic, outline, or raw input text.
2. If the user provided a rough draft or bullet points, expand them into a complete, authoritative article.
3. Write the content into a new `.md` file directly in the `_posts/` folder using the appropriate file creation tool.
4. Inform the user that the post has been created and provide the file path.

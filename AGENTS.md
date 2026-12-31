# Instructions for AI agents

This repo is the source for [wiki.meshmapper.net](https://wiki.meshmapper.net), the MeshMapper documentation. It is built with [Zensical](https://zensical.org/docs/). Readers are wardrivers, region admins and API developers, not Zensical users.

## The rules that matter most

1. **Use Zensical's own features.** Read the official docs page for a feature before you use it. Do not rely on memory: Zensical changes quickly, and MkDocs or Material for MkDocs advice is often out of date here.
2. **No custom CSS, JavaScript or HTML templates without the user's consent.** Follow [Before adding anything custom](#before-adding-anything-custom) first, every time.
3. **Keep the design uniform.** Follow the [Design guide](#design-guide) for which element to use where.
4. **Never change facts while changing form.** A layout or syntax change must leave the information intact.
5. **Keep old links working.** Moving or renaming a page needs a redirect. Renaming a heading breaks links to it.
6. **Run the strict build before you say you are done**, and look at the page in a browser.
7. **Do not commit or push unless the user asks.** Pushing to `main` publishes the site.

## Before adding anything custom

"Custom" means any of these:

- `extra_css` or `extra_javascript` in `zensical.toml`, or any new `.css` or `.js` file
- `<style>` or `<script>` tags, `style="..."` attributes or event attributes such as `onclick` in a page
- CSS classes that Zensical does not provide
- Template overrides through `custom_dir`
- Third-party scripts, widgets or embeds

**Step 1: check that Zensical does not already cover it.** Go through all of these, not just the first likely one:

| Check | Where |
| --- | --- |
| Page content and syntax | [Authoring](https://zensical.org/docs/authoring/markdown/) and every page under it (listed in [Syntax](#syntax)) |
| Header, announcement bar | [Header](https://zensical.org/docs/setup/header/) |
| Footer, social links, copyright | [Footer](https://zensical.org/docs/setup/footer/) |
| Colours, light and dark mode | [Colors](https://zensical.org/docs/setup/colors/) |
| Fonts | [Fonts](https://zensical.org/docs/setup/fonts/) |
| Logo, favicon, theme icons | [Logo and icons](https://zensical.org/docs/setup/logo-and-icons/) |
| Menu, tabs, table of contents, hiding page parts | [Navigation](https://zensical.org/docs/setup/navigation/) |
| Search | [Search](https://zensical.org/docs/setup/search/) |
| Tags | [Tags](https://zensical.org/docs/setup/tags/) |
| Repository link, edit buttons | [Repository](https://zensical.org/docs/setup/repository/) |
| Analytics, page feedback | [Analytics](https://zensical.org/docs/setup/analytics/) |
| Cookie consent, privacy | [Data privacy](https://zensical.org/docs/setup/data-privacy/) |
| Comments | [Comment system](https://zensical.org/docs/setup/comment-system/) |
| Plugins with built-in support | [Plugins](https://zensical.org/docs/compatibility/mkdocs/plugins/) |
| Markdown extensions | [Python Markdown](https://zensical.org/docs/compatibility/markdown/python-markdown/) and [Python Markdown Extensions](https://zensical.org/docs/compatibility/markdown/python-markdown-extensions/) |
| Recently added features | [Changelog](https://zensical.org/docs/changelog/) |

If something built in covers it, or comes close, use that. A slightly different look is not a reason for custom code.

**Step 2: ask the user, and wait for a clear yes.** Tell them:

- what you want to add, and why
- which of the pages above you checked, and why nothing there is enough
- the closest built-in option, and what would be lost by using it
- what the custom code will need in upkeep, including in light mode, in dark mode and on phones

A general request such as "make it look nicer" or "add a banner" is **not** consent to custom code. Neither is consent given earlier for something else. If you cannot ask, use the closest built-in option and say what is missing.

**Step 3: only after a yes**, follow [Customization](https://zensical.org/docs/customization/) and keep it as small as possible. This wiki uses [instant navigation](https://zensical.org/docs/setup/navigation/#instant-navigation), so scripts must subscribe to `document$` as described under [Additional JavaScript](https://zensical.org/docs/customization/#additional-javascript). `DOMContentLoaded` does not fire again when the reader changes page.

**Approved custom code:** the user has approved the items below. Keep them, but they are not consent to add more. Changing how they look, or adding to them, needs a new yes.

| What | Where |
| --- | --- |
| **Return to MeshMapper** button, in place of the repository link in the header and the phone menu | `overrides/partials/source.html`, styled in `docs/stylesheets/extra.css` |
| The logo's cyan for links, buttons, icons and the selected menu item, with a darker shade in light mode so text stays readable | `docs/stylesheets/extra.css`, and `primary` and `accent` set to `custom` in `zensical.toml` |
| Grey `question` boxes with cyan icons. They are not all cyan because `info` boxes already are | `docs/stylesheets/extra.css` |
| Red **Support on Ko-fi** button in the footer. It restyles the Ko-fi link from `extra.social` in `zensical.toml`, and its text is in the CSS | `docs/stylesheets/extra.css` |
| Live award list and request form | `docs/community/awards.md` |

`repo_url` in `zensical.toml` must stay: the button only shows when it is set, and the edit links use it. After a Zensical update, check that the button and the icon colours still look right.

`docs/community/awards.md` has a script and inline styles for its live award list and request form. Do not copy that pattern to other pages. When you edit it, use the theme's colour variables so it works in both light and dark mode. Do not submit the form to test it: it posts to the team's Discord.

## Where things are

| Path | What it is |
| --- | --- |
| `docs/` | Pages, in one folder per menu section |
| `docs/.nav.yml` | The menu |
| `docs/assets/` | Images, in folders that match the sections |
| `docs/stylesheets/extra.css` | The logo colours and the header button's style. See [Before adding anything custom](#before-adding-anything-custom) |
| `overrides/` | Template for the header button |
| `zensical.toml` | Site settings, theme, extensions and redirects |
| `RELEASE_NOTES.md` | Rules for release notes. Read it before touching `docs/release-notes/` |
| `tools/release_notes.py` | Writes release-notes pages |

Zensical's docs show each setting for both `zensical.toml` and `mkdocs.yml`. **This wiki uses `zensical.toml`**, so pick that tab. Do not add an `mkdocs.yml`.

## Common tasks

### Add a page

1. Check that no existing page already covers the topic. Extending a page is often better.
2. Create the file in the right folder, with a lowercase name and hyphens: `docs/map/my-topic.md`.
3. Start with one `#` title and a sentence or two on what the page is for. Use `##` and `###` below it, without skipping levels.

The page then shows up at the end of its section. To choose its place or give it a shorter menu name, list it in `docs/.nav.yml`. A new folder must be added there, or its pages are missing from the menu. Everything in a section folder is published, so do not leave drafts there.

The menu file is read by the [awesome-nav](https://zensical.org/docs/compatibility/mkdocs/plugins/) plugin. Do not add a `nav` setting to `zensical.toml`.

### Move or rename a page

1. Move the file and update every link to it.
2. Update its path in `docs/.nav.yml` if it is listed there.
3. Add the old path to `redirect_maps` in `zensical.toml`, and point any existing redirects at the new path. See [Redirects](https://zensical.org/docs/setup/redirects/).

Leave `docs/privacy.md` where it is: app stores may link to it.

### Rename a heading

A heading's link comes from its text, so a new text breaks old links to it. Keep the old one with an explicit ID:

```markdown
## New heading text { #old-heading-text }
```

### Add release notes

Follow `RELEASE_NOTES.md` and use the tool. Never write or list the pages by hand.

## Syntax

Every feature in this table is enabled. Open the linked page for the details and options before you use one.

| Need | Use | Official docs |
| --- | --- | --- |
| Note, tip, warning | `!!! note` | [Admonitions](https://zensical.org/docs/authoring/admonitions/) |
| Click-to-open box | `??? question "Title"` | [Collapsible blocks](https://zensical.org/docs/authoring/admonitions/#collapsible-blocks) |
| Alternatives, such as iOS and Android | `=== "Tab"` | [Content tabs](https://zensical.org/docs/authoring/content-tabs/) |
| Button | `{ .md-button }` | [Buttons](https://zensical.org/docs/authoring/buttons/) |
| Code, with title, line numbers or highlighted lines | fenced block | [Code blocks](https://zensical.org/docs/authoring/code-blocks/) |
| Notes inside code | `# (1)!` | [Code annotations](https://zensical.org/docs/authoring/code-blocks/#code-annotations) |
| Table | `\| a \| b \|` | [Data tables](https://zensical.org/docs/authoring/data-tables/) |
| Flowchart, sequence diagram | `mermaid` block | [Diagrams](https://zensical.org/docs/authoring/diagrams/) |
| Footnote | `[^1]` | [Footnotes](https://zensical.org/docs/authoring/footnotes/) |
| Highlight, strikethrough, sub- and superscript | `==text==`, `~~text~~`, `H~2~O`, `x^2^` | [Formatting](https://zensical.org/docs/authoring/formatting/) |
| Keyboard keys | `++ctrl+k++` | [Keyboard keys](https://zensical.org/docs/authoring/formatting/#add-keyboard-keys) |
| Card layout | `<div class="grid cards" markdown>` | [Grids](https://zensical.org/docs/authoring/grids/) |
| Icon or emoji | `:material-map:` | [Icons, emojis](https://zensical.org/docs/authoring/icons-emojis/) |
| Image size, alignment, caption | `{ width="300" }`, `/// caption` | [Images](https://zensical.org/docs/authoring/images/) |
| Task list, definition list | `- [x]`, `:   text` | [Lists](https://zensical.org/docs/authoring/lists/) |
| Explain an abbreviation | `*[SNR]: Signal-to-noise ratio` | [Tooltips](https://zensical.org/docs/authoring/tooltips/#add-abbreviations) |
| Menu title, description, page icon, hiding parts | front matter | [Front matter](https://zensical.org/docs/authoring/frontmatter/) |

**Not available here:**

- [Math](https://zensical.org/docs/authoring/math/) needs custom JavaScript, so it needs consent.
- [Directives](https://zensical.org/docs/authoring/directives/) are in early access and not installed.
- Template syntax such as `{{ variable }}` is not processed. The macros plugin is off.

**If syntax is not enabled, it shows up as plain text and the build does not warn you.** If you need a feature that is not in the table, follow the *Configuration* part of its docs page and add it to `markdown_extensions` or `theme.features` in `zensical.toml`. This is a built-in setting, not custom code, but tell the user. Extensions apply to every page, so check that existing pages have not changed. For example, `pymdownx.smartsymbols` was left out because it turns "3/5" into "⅗".

### The details that go wrong most

**Indent by four spaces.** Everything inside an admonition, tab or list item needs four spaces, including code blocks. Leave a blank line before a list.

````markdown
!!! warning "Firmware requirement"
    Requires firmware **1.10 or newer**.

    ```bash
    set radio 910.525,62.5,7,5
    ```

1. Open **Settings**.

    This paragraph belongs to step 1.

2. Tap **Data**.
````

**Admonitions:** use a [supported type](https://zensical.org/docs/authoring/admonitions/#supported-types). Unsupported ones, such as `important`, get no icon or colour of their own. [Callouts](#callouts) says which type this wiki uses for what.

**FAQ entries** use `??? question`. When other pages or the app need to link straight to one, give it an ID with the block form, as in `docs/help/troubleshooting.md`. Links to it then open it:

```markdown
/// details | The map is slow or unresponsive on my device.
    type: question
    attrs: {id: map-slow}

The answer goes here, without indentation.
///
```

**Tabs:**

```markdown
=== "iOS"

    Steps for iOS.

=== "Android"

    Steps for Android.
```

**Buttons:**

```markdown
[Submit a report](https://meshmapper.net?createticket){ .md-button .md-button--primary }
```

**Links:** link to the source file with a relative path, never to the published address. The build then catches broken links and headings (see [Validation](https://zensical.org/docs/setup/validation/)).

```markdown
See [Smart Pinging](../app/wardriving-modes.md#smart-pinging).
```

**Images:** always describe what the image shows. Every image opens larger when clicked, with no extra markup. Check it in both light and dark mode. Prefer a `mermaid` diagram to a new image for simple flows.

```markdown
![A packet travels from A to B to C and is heard by Observer 1.](../assets/map/backbone-path-links.svg)
```

**Code blocks:** always name the language, such as `bash`, `json` or `yaml`.

**HTML:** only where the docs call for it, such as the wrapper for grids. If you are writing other HTML, look for a Markdown feature first.

## Design guide

Every page should look like it was made by the same person. These rules decide **which** element to use. [Syntax](#syntax) shows **how** to write it.

- Pick the element by what the content *is*, not by how it looks.
- Start with plain text. Add an element only when it makes the page easier to use.
- If no rule fits, copy how a similar page does it. If you think a new pattern is needed, ask the user and then add it here.
- Some older pages do not follow every rule. Fix the part you are editing, but do not restyle whole pages unless the user asks.

### Which element to use

| Content | Use | Do not use |
| --- | --- | --- |
| Explanation, background | Paragraphs | A callout |
| Steps in a fixed order | Numbered list. If the steps are long, numbered headings such as `### 1. Run the Installer` | Bullets, tabs |
| Options, features or facts in any order | Bullets, starting with a **bold** term if each has a name | Numbers |
| Items that share the same properties, such as settings, API fields, limits or error messages | [Table](https://zensical.org/docs/authoring/data-tables/) | A long bullet list |
| The same task on different platforms or tools, where a reader needs only one | [Tabs](https://zensical.org/docs/authoring/content-tabs/) | One heading per platform |
| Different things a reader may want to compare or read in full | Headings | Tabs, which hide content |
| A question and its answer, on the FAQ and Troubleshooting pages | [Collapsible](https://zensical.org/docs/authoring/admonitions/#collapsible-blocks) `question` | An open `!!! question` |
| Something the reader must not miss | A [callout](#callouts) | Bold paragraphs, capitals, emojis |
| A command, request, response or config file | [Code block](https://zensical.org/docs/authoring/code-blocks/) with a language | A screenshot |
| A value, field name, file name or short command in a sentence | `inline code` | Bold, quotes |
| A button, menu or setting in the app or on the website | **Bold** | Inline code, quotes |
| A key on the keyboard | [Keyboard keys](https://zensical.org/docs/authoring/formatting/#add-keyboard-keys) | Inline code |
| A flow or sequence with a few steps | [Mermaid diagram](https://zensical.org/docs/authoring/diagrams/) | A new image |
| Where something is on screen | Screenshot, only if the text is not enough | A screenshot for every step |
| The one main action on a page | [Button](https://zensical.org/docs/authoring/buttons/) | A button for ordinary links |
| Links to the pages in a section, on its `index.md` | Bullets with a bold link and a short description, as in `docs/app/index.md` | [Cards](https://zensical.org/docs/authoring/grids/), unless the user wants the overview pages changed together |

Do not hide content the reader needs to finish a task inside a collapsible.

### Callouts

The type has a fixed meaning, so a colour always means the same thing:

| Type | Use it for | Example |
| --- | --- | --- |
| `note` | A detail or exception that is easy to miss | "Antenna choice resets" |
| `info` | Background, version differences and upcoming changes | "Using an older app?" |
| `tip` | Optional advice that makes things easier or better | "The best fix is multi-byte" |
| `warning` | A requirement, or something that will fail or surprise the reader | "Firmware requirement" |
| `danger` | Permanent loss of data. Nothing else | "This permanently deletes repeaters" |
| `example` | A worked example with real numbers or a scenario | Admin Panel settings |
| `question` | FAQ and troubleshooting entries, always collapsible | "The map is slow" |

- Do not use other types, even those Zensical supports.
- Give it a short title that says the point, not "Note" or "Important".
- Keep it to a few sentences. Longer content needs its own heading.
- Put it right before the step or text it is about. A warning goes **before** the action, never after.
- Never stack callouts. Aim for no more than one per section.

### Headings and page layout

- One `#` title per page, close to the page's name in the menu.
- An introduction of one to three sentences comes next, before any heading, callout or image.
- `##` for main parts and `###` below them. Avoid `####`: split the section or the page instead.
- Write headings in Title Case. The API pages use sentence case, so match them there.
- Number headings only when they are steps in order.
- No emojis or icons in headings. The exceptions are `## ✨ New` and `## 🐛 Fixes` in release notes.
- Do not use bold text as a heading. Use a real heading so it shows in the table of contents.
- Do not add `---` dividers. Headings already separate the parts.

Follow the same order as similar pages:

| Page type | Order | Good example |
| --- | --- | --- |
| Setup guide | Introduction, Prerequisites, numbered steps, how to verify it worked | `docs/observers/native-firmware.md` |
| API reference | Introduction with the request, Authentication, Parameters, Response, Call limits, Caching, Errors, Example. Leave out what does not apply | `docs/api/zones.md` |
| Feature explanation | What it is, how it works, what the reader sees, related pages | `docs/map/multi-byte-repeaters.md` |
| Settings reference | One heading per group, in the same order as in the app | `docs/app/settings-reference.md` |
| Question and answer | One heading per topic, collapsible questions below | `docs/help/troubleshooting.md` |
| Release notes | Set by `RELEASE_NOTES.md` | `docs/release-notes/` |

### Small things that must match

- **Paths through menus:** bold, with `→` between the parts: **Settings → Data → Offline Sessions**. Not `>`.
- **Buttons:** always `{ .md-button .md-button--primary }`, with a label that starts with a verb. At most one per page. Add `target="_blank" rel="noopener"` when it leaves the wiki.
- **Link text:** say where it goes, such as `See the [Connection Guide](connection-guide.md)`. Never "click here" or a bare address.
- **Icons:** only when they carry meaning, such as an icon the reader must find in the app. Not as decoration.
- **Emojis:** only when they show something that exists in the app or on the map, such as 🚫 in a private repeater's name.
- **Images:** in the matching folder under `docs/assets/`, named for what they show: `ping-types.svg`. Put the image after the text that introduces it. Diagrams made as images follow the existing ones in `docs/assets/map/`: SVG, dark background and the same colours.
- **Colours:** never set your own on a page. The site's colours are set once, in `docs/stylesheets/extra.css`. If approved custom CSS needs a colour, use the theme's variables, such as `var(--md-accent-fg-color)`. When you describe map colours, use the names in `docs/map/visuals.md`.
- **Footnotes, highlighted text, and notes inside code:** available, but rarely the best choice. Try a sentence in the text first.

## Writing

- Say what the reader can do or will notice. Leave out internal details.
- Use short sentences and plain words. Explain a term the first time it appears, or link to the page that does.
- Write names from the app or website exactly as shown there.
- Follow the spelling the page already uses, such as "colour" or "color".
- Do not guess about how MeshMapper behaves. If you cannot confirm it from the wiki or the user, ask.
- Use example values in samples. Never include real API keys, locations or contact details.

## Check your work

```bash
python -m pip install zensical pyyaml
zensical serve  # preview at http://localhost:8000
ZENSICAL=zensical python tools/release_notes.py check  # must pass, same check as the deploy
```

See [Preview](https://zensical.org/docs/usage/preview/) and [Build](https://zensical.org/docs/usage/build/). If the output looks stale, try `zensical build --clean`.

Before you finish:

- [ ] The check above passes. It validates the menu and runs the strict build.
- [ ] You looked at the page in light mode, in dark mode and at phone width.
- [ ] It follows the [Design guide](#design-guide), and looks like the other pages in its section.
- [ ] No raw syntax such as `===`, `!!!`, `///` or `{ .class }` is visible on the page.
- [ ] The page is where you expect it in the menu. `zensical build --strict` does **not** report a missing page in `docs/.nav.yml`, but the check above does.
- [ ] Moved pages have a redirect, and renamed headings keep their old ID.
- [ ] No custom CSS, JavaScript, inline styles or templates were added without consent.

If you changed `docs/.nav.yml`, `docs/release-notes/` or `tools/`, also run the tests, with the same Python that has Zensical and PyYAML installed:

```bash
ZENSICAL=zensical python -m unittest discover -s tools/tests -t .
```

When you report back, say what you changed, what you checked and what you did not check.

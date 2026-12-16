# attentionbio.com

The Attention Bio website, served by GitHub Pages from this repo. Any change committed to `main` is live in about a minute.

## Where the words live

| To change | Edit |
|---|---|
| Anything on the home page (headline, services, project cards, coming-soon posts, about, timeline, contact) | `_data/home.yml` |
| A blog post | `blog/<post-name>.md` |
| Add a blog post | copy `blog/_new-post-template.md`, rename it, fill it in |
| Post figures and data | `blog/<post-name>/figures/` and `blog/<post-name>/data/` |

The quickest way to edit: open this repo on github.com and press `.` to open the browser editor, or click a file and then the pencil icon. Commit, wait a minute, refresh the site.

## Text formatting

- `**bold**`, `*italic*`, `[link text](https://example.com)`
- In `_data/home.yml`, keep the indentation (spaces) as it is. Text after `>` or `|` can run over several lines. Put text in quotes if it contains a colon followed by a space.
- Post titles must not contain the word "what".

## Look and layout (rarely needed)

- `_layouts/home.html`: home page structure and styles
- `_layouts/post.html`: blog post structure and styles
- `_includes/`: logo, service icons, project card
- `favicon.svg`: browser-tab icon

If a commit breaks the build, GitHub keeps the previous version live and emails the repo owner. The Actions tab shows the error.

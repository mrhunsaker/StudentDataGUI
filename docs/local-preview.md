# Preview and build documentation locally

The documentation site uses Zensical with the Catppuccin theme configuration in `mkdocs.yml`. Mermaid diagrams are authored as fenced `mermaid` blocks and rendered by Mermaid.js.

## Requirements

- Python environment capable of running `uv`.
- Internet access for the first-time tool and Mermaid CDN downloads.

Install [uv](https://docs.astral.sh/uv/) using its official installation instructions.

## Preview

From the repository root:

```bash
uv run --with zensical --with catppuccin-zensical zensical serve
```

Open the local address printed by Zensical. The preview server rebuilds pages as files change.

## Build

```bash
uv run --with zensical --with catppuccin-zensical zensical build --clean
```

The generated static site is written to `site/`.

## Mermaid diagrams

The configuration uses `pymdownx.superfences` to mark Mermaid code blocks and loads Mermaid.js from a CDN. The initialization script is `docs/javascripts/mermaid-init.js`.

Example:

```mermaid
flowchart LR
    A[Source] --> B[Transform]
    B --> C[Validate]
    C --> D[Publish]
```

If diagrams display as code instead of rendered diagrams:

1. Confirm the Markdown extension configuration in `mkdocs.yml`.
2. Confirm the generated page contains an element with the `mermaid` class.
3. Check browser developer tools for a blocked CDN request or JavaScript error.
4. Verify that `javascripts/mermaid-init.js` is included in the generated site.

## CI deployment

The GitHub Actions workflow in `.github/workflows/docs.yml` installs Zensical and the Catppuccin theme, builds the site, uploads the `site/` artifact, and deploys it to GitHub Pages. A successful workflow is necessary but still review the published pages and Mermaid diagrams in a browser.

# Preview and build locally

Install [uv](https://docs.astral.sh/uv/), then run these commands from the repository root.

## Preview

```bash
uv run --with zensical --with catppuccin-zensical zensical serve
```

## Build

```bash
uv run --with zensical --with catppuccin-zensical zensical build --clean
```

The generated site is written to `site/`.

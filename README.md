# Pixel Metroidvania Maker documentation

[Read the manual](https://hyunter777.github.io/pixel-metroidvania-maker-docs/)

English user guides and reference pages for Pixel Metroidvania Maker.

## Build

Use Python 3.12:

```sh
python -m pip install --user -r requirements.txt
python scripts/build.py
```

Preview the manual locally with `python -m mkdocs serve`. The build writes the static site to `site/` and runs content checks. GitHub Actions builds and deploys `site/` on push to `main`.

## Add a language

English pages live in `docs/en/`. Add folders such as `docs/ko/` or `docs/ja/`, then add their locale entries to the `i18n` plugin in `mkdocs.yml`. English is the default root locale.

## Contribute

Follow `outline.md` and `screenshots-needed.md`. Use direct instructions and factual present-tense sentences. Keep menu paths, button names and examples aligned with the package.

Documentation copyright © FlyCat. The purchased package carries its own distribution license. Support: hyunter@flycat.co.kr.

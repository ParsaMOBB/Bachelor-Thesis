# Bachelor's Project Thesis

This repository contains Amirparsa Mobed's (امیرپارسا موبد) bachelor's project thesis on reducing Rebeca semantic models using weak timed bisimulation.

A Persian README is available as [`README.fa.md`](README.fa.md).

## Repository layout

- `template/` is the immutable reference LaTeX template.
- `thesis/` contains the Persian source. After a successful build, copy `thesis/main.pdf` to the repository root as `thesis.pdf`.
- `thesis-en/` contains the parallel English source. The English build writes `thesis-en/main.pdf`.
- `thesis.pdf` and `thesis-en/main.pdf` are the tracked PDFs for the two editions.
- `bilingual.lock` records a content hash of each edition's chapter sources. CI rejects a change that updates only one edition.

The template is based on [sinamomken/tehran-thesis](https://github.com/sinamomken/tehran-thesis). The English edition is a left-to-right document with the same chapter structure; it uses the University of Tehran Latin title and abstract pages and does not load the Persian class or fonts.

## Build

```sh
# Persian
cd thesis
latexmk -bibtex -pdf main.tex
cp main.pdf ../thesis.pdf

# English
cd thesis-en
latexmk -xelatex -interaction=nonstopmode main.tex
```

If `latexmk` is unavailable for the English edition, run `xelatex main.tex` twice, then `bibtex main`, then two further `xelatex` runs.

## Bilingual sync

The two editions must keep the same chapter, section, figure, table, and algorithm structure. After editing either edition:

```sh
python3 tools/check-bilingual-sync.py --write
```

CI builds both PDFs and fails if the structure drifts or if only one edition's source hash changed.

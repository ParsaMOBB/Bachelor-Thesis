# Bachelor's Project Thesis

This repository contains Amirparsa Mobed's bachelor's project thesis on reducing Rebeca semantic models using weak timed bisimulation.

## Repository layout

- `template/` is the immutable reference LaTeX template.
- `thesis/` contains the Persian source and its generated PDF.
- `thesis-en/` contains the parallel English source and build entry point.
- `thesis.pdf` is the latest Persian output. The English build writes `thesis-en/main.pdf`.

The template is based on [sinamomken/tehran-thesis](https://github.com/sinamomken/tehran-thesis). The English source uses a standalone report layout so it can be compiled independently while reusing the thesis figures and bibliography.

## Build the English version

```sh
cd thesis-en
latexmk -xelatex -interaction=nonstopmode main.tex
```

If `latexmk` is unavailable, run `xelatex main.tex` twice followed by `bibtex main` and two further `xelatex` runs.

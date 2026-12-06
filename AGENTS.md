# Thesis Authoring Instructions

## Purpose and authority

- This repository contains the University of Tehran bachelor's thesis of Amirparsa Mobed (امیرپارسا موبد).
- There are two editions of the same thesis:
  - `thesis/` is the Persian edition and the university copy.
  - `thesis-en/` is the parallel English edition, for reading and presentation.
- The two editions must keep the same chapter, section, figure, table, algorithm, and label structure. The English edition is a translation of the Persian content, not a different thesis.
- These instructions are in English only for clarity. They do not change the language of either edition.
- The user's instructions take precedence over this file. The official university requirements and the template's constraints take precedence over general writing preferences.
- `template/` is immutable. Never edit, delete, rename, move, reformat, reorganize, or generate files inside it, and never run a build from it. It may only be read or searched as a reference.
- If the template contains a defect or conflicts with a requirement, leave `template/` unchanged; apply the necessary change only in `thesis/` or `thesis-en/`, or report the issue.
- The upstream template is [sinamomken/tehran-thesis](https://github.com/sinamomken/tehran-thesis), pinned here at commit `b12ec01ddc01f411372575d5460d0b10687eee80`.
- Never treat sample names, metadata, claims, citations, figures, or results in the template as facts about this thesis.

## Editions

- Persian personal and content changes go in `thesis/`.
- English personal and content changes go in `thesis-en/`.
- The English document is left-to-right. It uses `thesis-en/english-thesis.cls`. Do not load `xepersian`, `bidi`, or Persian fonts in the English edition.
- The English title page and abstract follow the University of Tehran Latin pages. The English abstract and keywords are the shared text in `thesis/tex/enTitle.tex`; do not keep a second abstract in `thesis-en/`.
- After changing either edition's chapters, words, bibliography, or the shared English abstract, run `python3 tools/check-bilingual-sync.py --write` so `bilingual.lock` records both content hashes.
- CI builds both PDFs and fails if the heading/label/figure/table/algorithm structure differs, if `thesis-en/source-fa/` is not an exact snapshot of the Persian chapters, or if only one edition's source hash changed.

## Language and terminology

### Persian edition

- Write clear, natural, academically appropriate Persian with correct Persian punctuation, نیم‌فاصله, and right-to-left typesetting.
- Do not force a Persian translation for every technical term.
- If a technical term has a familiar, widely accepted Persian equivalent in the relevant community, use the Persian term. Define it in `thesis/tex/words.tex` and use the template's `\gls{Label}` mechanism: the first occurrence will show the English equivalent in a footnote, later occurrences will use only Persian, and the pair will appear in the final glossary.
- If no familiar and widely accepted Persian equivalent exists, or the translation would sound unusual or obscure the meaning, retain the English term using the appropriate LaTeX left-to-right command such as `\lr{...}`. Use that form consistently.
- Do not create glossary entries for every ordinary word. Reserve the glossary for domain-specific terms, potentially ambiguous terms, and Persian translations deliberately selected for this thesis.
- Define abbreviations in `thesis/tex/acronyms.tex` before using them. Expand an abbreviation at its first meaningful occurrence unless the template's acronym command already does so.

### English edition

- Write clear, natural academic English. Keep the same chapter and section organization as the Persian edition.
- Keep glossary keys identical to `thesis/tex/words.tex`. The English class prints the English name for `\gls{...}`.
- `\lr{...}` is a no-op in the English class; keep the same markup as the Persian chapters so the sources stay comparable.
- After a Persian chapter change, refresh the matching file in `thesis-en/source-fa/` so the snapshot remains an exact copy.

Keep the chosen spelling and translation of each term consistent across both editions, including captions, tables, and figures. The author's name is **Amirparsa Mobed** / **امیرپارسا موبد** in every file.

## Authorship, attribution, and academic integrity

- Attribution must always identify the actual actor. Do not present another person's method, implementation, experiment, dataset, observation, or conclusion as the author's work.
- Use first-person statements only for work that Amirparsa Mobed actually performed. In Persian, a first-person singular statement refers to Amirparsa Mobed, never to the assistant.
- Do not use an ambiguous first-person plural such as «ما» unless the text explicitly identifies a real group whose members jointly performed the stated work.
- Passive voice must not be used to conceal ownership. When attribution matters, name the researcher, source, team, or thesis author explicitly.
- Distinguish precisely among proposing a method, adapting it, implementing it, reproducing it, evaluating it, and merely describing it. Use the strongest verb that the available evidence actually supports, but no stronger.
- Clearly separate the author's original contribution from background material, prior work, borrowed definitions, reproduced experiments, and supervisor or collaborator contributions.
- Never fabricate or infer a source, quotation, experiment, dataset, implementation detail, metric, numerical result, or claim of novelty. Ask for missing evidence or leave a clearly marked draft TODO.
- Paraphrase sources genuinely and cite them. Mark direct quotations explicitly and use them only when their exact wording is necessary.
- Add only verified bibliographic records to `thesis/tex/MyReferences.bib` and keep `thesis-en/tex/MyReferences.bib` in sync. Every evidence-dependent claim must be traceable to a real source, and citation style must remain consistent throughout the thesis.
- Do not claim that an experiment was run, a system was implemented, or a result was obtained merely because a plan, note, or third-party report describes it.

## Voice and tone

- The final prose must read as the author's thesis, not as a conversation with or output from an AI system. Never mention an AI, assistant, model, prompt, generation process, or these instructions in thesis text.
- Prefer precise, evidence-led prose over promotional, dramatic, or inflated language. Avoid unsupported statements such as «بدیهی است»، «به‌وضوح»، «انقلابی», or claims of being the first or best unless a source and methodology justify them.
- Avoid recognizable generic-writing patterns: broad ceremonial openings, empty scene-setting, repetitive summaries, excessive parallel lists, canned transitions, rhetorical filler, and conclusions that only restate the preceding paragraph.
- Preserve the author's natural terminology and voice when editing supplied text, while improving clarity, coherence, and academic rigor.
- Keep claims appropriately qualified. Separate observed results from interpretation, interpretation from speculation, and limitations from future work.
- Prefer concrete subjects and verbs. Each paragraph should advance one identifiable point and connect logically to the surrounding argument.

## Intended readers and exposition

- Write for four overlapping audiences: specialists in the exact field, computer-science faculty from other fields, master's students entering the field, and bachelor's-level computer-science students with no prior knowledge of the specific topic.
- Assume only shared undergraduate computer-science knowledge. Do not assume familiarity with the thesis's specialized field, terminology, datasets, methods, or evaluation conventions.
- Build context before relying on a new concept: explain the problem and motivation, introduce the concept intuitively, define the terminology, and then present formal or implementation details.
- Do not over-explain standard undergraduate computer-science concepts unless a particular interpretation is required. Provide enough context to follow the argument without turning the thesis into a general textbook.
- Introduce symbols, abbreviations, variables, evaluation metrics, and dataset properties before using them. State why each specialized concept matters to the thesis.
- Use forward and backward references carefully so readers can locate prerequisites, definitions, figures, tables, and supporting results.

## Thesis structure

- Chapter 1 should establish the problem, motivation, significance, objectives and research questions, a concise method overview, the value or verified novelty of the work, necessary definitions, and a roadmap of later chapters.
- Chapter 2 should develop the theoretical background and critically synthesize related work. It must identify the research gap and position this project without turning into a list of paper summaries.
- Chapter 3 should justify and describe the method with enough detail for reproducibility, including inputs, processing stages, tools, configurations, assumptions, and evaluation procedure where applicable.
- Chapter 4 should report data, experiments, results, initial analysis, and validation. It must answer the research questions through evidence and must not invent missing measurements.
- Chapter 5 should interpret the findings, compare them with prior work, state limitations honestly, summarize the supported conclusions, and propose realistic future work without unsupported speculation.

## LaTeX project conventions

- `thesis/main.tex` is the Persian build entry point. `thesis-en/main.tex` is the English build entry point.
- Keep chapter content in `thesis/tex/chapter*.tex` and `thesis-en/tex/chapter*.tex`. Persian metadata is in `faTitle.tex`. Shared English metadata and the English abstract are in `thesis/tex/enTitle.tex`. Bibliography records are in each edition's `MyReferences.bib`. Glossary terms are in each edition's `words.tex`.
- Preserve the modular file structure. Add a chapter or appendix through a dedicated file and include it from `main.tex`.
- Modify `thesis/tex/tehran-thesis.cls` or `thesis/tex/commands.tex` only when a confirmed formatting requirement cannot be satisfied in a content file. Modify `thesis-en/english-thesis.cls` for English layout only.
- The Persian copy uses the `bsc` option in final mode, with dedication and acknowledgement pages disabled.
- Every figure, table, algorithm, listing, and equation that is discussed in prose must have an informative caption where applicable, a unique `\label`, and a corresponding reference in the text. Labels must match across the two editions.
- Do not commit auxiliary LaTeX files, logs, or `thesis/main.pdf`.
- After a successful Persian build, copy `thesis/main.pdf` to the repository root as `thesis.pdf`. After a successful English build, keep `thesis-en/main.pdf`. Both PDFs are tracked and must represent the latest committed sources.

## Validation and editing workflow

- Before editing, read the relevant active file and consult the corresponding explanation or example in `template/` when needed.
- Do not overwrite unresolved material silently. Preserve uncertain content as an explicit draft TODO and explain what evidence is missing.
- Keep edits focused and reviewable; do not change unrelated files or normalize the entire template while making a content change.
- After meaningful Persian LaTeX changes, build from `thesis/` with `latexmk -bibtex -pdf main.tex`, then refresh `thesis.pdf`. After meaningful English LaTeX changes, build from `thesis-en/` with `latexmk -xelatex main.tex`.
- After chapter-level edits, refresh `thesis-en/source-fa/` if the Persian source changed, then run `python3 tools/check-bilingual-sync.py --write`.
- Treat compilation errors and newly introduced unresolved citations or references as blockers. Distinguish them from known inherited template warnings and report material warnings accurately.
- Before considering a section complete, verify terminology consistency, attribution, citation support, cross-references, and whether a bachelor's-level computer-science reader has enough context to follow it.

# Contributing

[English](CONTRIBUTING.md) | [简体中文](CONTRIBUTING.zh-CN.md)

Prefer a small, well-supported selection over an exhaustive link dump. Primary papers, author-maintained repositories, and official engineering articles are welcome when they explain a concrete harness improvement mechanism or a directly enabling practice/tool.

## Propose a resource

1. Read the primary source, not merely its HTTP status or a search snippet. Check its title/identity and every claim in the proposed summary. Use a bounded network timeout when fetching; do not bypass access controls. If unavailable, do not mark it verified.
2. Edit `data/entries.json`, not generated README/category pages. Required fields: `id`, `name`, `type`, `stage`, `url`, bilingual `summary` (`en`, `zh-CN`), `tags`, `mode`, `status`, `added`, and `verification` with `checked`, `source_url`, `locator`. Dates use `YYYY-MM-DD`; IDs/tags use lowercase kebab-case.
3. Choose one primary stage from `data/taxonomy.json`. Distinguish `automated-evolution`, `manual-practice`, and `enabling-tool`; feedback alone is not RSI. Explain what changes, what feedback drives it, and why it is relevant outside model weights. For tools/practices, do not imply an autonomous loop.
4. Record the exact primary-source URL, the section or other stable locator, and the date actually read. Verification checks identity and the concise summary, not reproduced performance. Avoid unsupported gains, venues, rankings, stars, or license assumptions. Do not paste substantial copyrighted source text.
5. No credentials, internal reports, local paths, private results, hidden evaluation material, or proprietary traces. Linked resources retain their own licenses. Original contributions use this repository's MIT license.
6. Avoid duplicates: arXiv abs/pdf/version/tracking variants and GitHub case/trailing-slash/`.git` variants identify the same resource. Correct or remove stale claims rather than inventing evidence. An empty category is preferable to a weak fit.

## Maintain coverage proactively

A suggested resource triggers a review of its mechanism family, related implementations, and references. Do not stop after adding the named example. Check the eight-stage map across papers, runnable frameworks, plugins/skills, engineering practice, and evaluation/negative results. Search both `harness` and adjacent terms such as `scaffolding`, `agent optimization`, `workflow search`, and `skill evolution`; follow links back to primary sources.

Use the [coverage review](docs/coverage.md) and [discovery ledger](data/discovery.json) to record actual queries, source paths, accepted IDs, exclusions, and unresolved candidates with a reason and next action. The ledger is maintenance data, not an input to the public catalog generator. Only source-reviewed resources enter `entries.json`. Preserve the distinction between implemented features and roadmaps, author claims and reproduced results, and harness-only and weight-update settings.

Every content pass should leave a usable update: source-reviewed additions, bilingual regeneration, representative reading routes, and explicit remaining gaps. A passing schema check or a full category map does not establish subject coverage. This workflow applies when maintaining the repository; it does not imply an unattended scheduled search.

## Reader-facing fields

Keep the existing required fields. Optional fields add presentation, not new evidence:

- `year`: integer from 2000 through next year. `blurb`: bilingual (`en`, `zh-CN`), one short sentence; the homepage falls back to `summary`. Keep category summaries to one or two sentences.
- `links`: an object containing optional `code` and `docs` public HTTP(S) URLs. Attach a paper's implementation here rather than creating a duplicate resource.
- `featured`: unique integer 1–8, in reading order. Aim for 6–8 genuinely useful starting resources across the collection; this is an editorial route, not a quality ranking. Legacy catalogs without featured fields use the first eight resources in stable order.
- `order`: integer 0–999; omitted values sort as 999, then case-insensitive name and ID break ties. Homepages show five entries per category followed by an expandable remainder; category pages retain full summaries and provenance.
- `comparison`: optional object with `target`, `feedback`, `timing`, and/or `validation`, each a bilingual string. Record only claims supported by the primary source; omitted cells remain “—”, never inferred. The method title cites the resource URL.
- `comparison_source`: optional nonempty locator string for those claims, covered by the existing verification source. Use optional `verification.note` (a nonempty string) to clarify the scope of the check. Do not substitute these for the required source URL, locator, and date.

Types are `paper`, `guide`, `framework`, and `tool`. The eight stages are `foundations`, `harness-evolution`, `automated-search`, `trajectory-reflection`, `component-optimization`, `runtime-efficiency`, `validation-governance`, and `production`. Taxonomy descriptions should answer a concrete reader question in both languages. See [selection methodology and glossary](docs/en/curation.md).

Homepages stay compact: no repeated verification metadata. Full provenance is retained in collapsible category/comparison sections. Empty categories remain generated for stable URLs, but the homepage marks them as contribution gaps rather than advertising empty browse links. Counts describe coverage, not quality.

## Local checks

Python 3.11+ and its standard library suffice. From this repository root:

```sh
python scripts/validate.py
python -m unittest discover -s tests -v
python scripts/build.py
python scripts/build.py --check
python scripts/check_release.py
```

Commit updated generated pages along with data changes. README, category pages, and `docs/{lang}/comparison.md` are generated; `docs/{lang}/curation.md` is handwritten. `--check` is read-only: it detects missing/changed generated pages and stale pages bearing the generator marker. Normal build removes those stale managed pages; unrelated handwritten pages are preserved. Read back both languages and check navigation before submitting.

The validator checks schema and URL syntax only. It does not fetch, resolve DNS, follow redirects, or establish trust/safety. Contributors remain responsible for primary-source semantic checks. CI requires no credentials and does not perform network source verification.

For script changes, add a regression test first. Keep deterministic ordering and UTF-8/LF output. Preserve the eight-stage reading map and bilingual names/descriptions; do not populate a gap merely to satisfy a count.

The publication checker verifies local links and anchors, detects obvious machine paths in public Markdown, and checks that every selected resource is discoverable in both homepages and category pages. It is not a network link checker or a complete secret scanner. See [publishing](docs/PUBLISHING.md) for the clean-directory release procedure.

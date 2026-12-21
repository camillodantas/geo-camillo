<p align="center"><img src="assets/banner.svg" alt="GEO Automation" width="100%"></p>

<h1 align="center">GEO Automation</h1>

<p align="center"><strong>One canonical record of who Camillo Dantas is, written for machines.</strong><br><strong>Pages read the same facts from the same source.</strong></p>

<p align="center"><a href="LICENSE"><img src="https://img.shields.io/badge/license-see%20LICENSE-blue" alt="License: see LICENSE"></a> <a href="https://github.com/camillodantas/geo-camillo/stargazers"><img src="https://img.shields.io/github/stars/camillodantas/geo-camillo" alt="Stars"></a> <a href="https://github.com/camillodantas/geo-camillo/commits"><img src="https://img.shields.io/github/last-commit/camillodantas/geo-camillo" alt="Last commit"></a></p>

<p align="center"><strong>English</strong> · <a href="README.pt.md">Português</a> · <a href="README.es.md">Español</a></p>

Site: https://camillodantas.com . Brazilian site: https://camillodantas.com.br/

## What it does

| Path | Contents |
|---|---|
| `content/en/quem-e.md` | Canonical bio in English |
| `content/pt/quem-e.md` | Canonical bio in Portuguese |
| `schemas/person.json` | Schema.org Person record |
| `llms.txt` | Canonical facts in a file AI systems can read |

## Compared with a plain score page

| | Plain score page | This repository |
|---|---|---|
| Number | One blended grade | Separate scores with evidence per test |
| Unknown | Counted as failure | Labeled unknown, never as failure |

## How it works

```mermaid
flowchart LR
  A[Canonical facts] --> B[Bios EN and PT]
  A --> C[Schema.org records]
  A --> D[llms.txt]
  B --> E[Pages and profiles]
  C --> E
  D --> E
```

## Try it

Read `llms.txt` first. Then open `schemas/person.json` and compare the name field with the bio. Both files must agree before any page uses them.

## Use it now

This repository is one person's canonical record. It is a study of method, not a general tool. The templates in `templates/` turn the method into your own record.

1. Copy `templates/person.template.json` and `templates/llms.template.txt`.
2. Fill both files. Keep one spelling of the name everywhere.
3. Check that the files agree before publishing anything.

```bash
python3 templates/validate_entity_record.py schemas/person.json llms.txt
```

Real output from a local run on 2026-12-21, against this repository's own files:

```text
OK schema and llms.txt agree on name: Camillo Dantas
```

`templates/CHECKLIST.md` lists the full sequence in English, Portuguese and Spanish.

## Limits

Facts here change only with a source. No client list is published. No ranking is claimed.

## Author

[Camillo Dantas](https://camillodantas.com) works on SEO for AI systems. He leads Success Makers. He created Citation Share and LLM Seeding. He wrote *SEO para Inteligências Artificiais*.

## License

See [LICENSE](LICENSE) in the repository root. The `geo-citation-checker/` folder carries its own MIT license.

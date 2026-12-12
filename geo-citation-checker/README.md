# geo-citation-checker

Measure whether AI assistants mention your brand — reproducibly.

A small, dependency-free Python tool that (1) generates a fixed set of
prompts to ask AI assistants about a category and location, and (2) scores
the answers you paste back: was your brand mentioned, in what position
relative to competitors, and what is your citation share across answers.

No network calls, no API keys, no scraping. You ask the questions in the
assistants you use, save the answers as JSON, and score them locally.
Results describe those answers only — they do not promise future citations,
rankings, traffic, or revenue.

## Usage

```sh
# 1. Generate the prompt set
python3 geo_citation_checker.py prompts --category dentists --location Santos

# 2. Paste answers into a JSON list, then score
python3 geo_citation_checker.py score --brand "Beta Dental" \
  --answers examples/answers.json --competitors "Alpha Clinic,Gamma Odonto"
```

## Tests

```sh
python3 -m pytest tests/ -q
```

## Method notes

- Same prompts, same order, every run: comparable over time.
- Repeat each prompt on different days/models; single answers vary.
- Record model, date, and prompt next to each answer for auditability.

## Português

Ferramenta aberta e sem dependências para medir se assistentes de IA citam
sua marca: gera um conjunto fixo e reproduzível de perguntas por categoria e
cidade e pontua as respostas coladas — menção, posição frente a concorrentes
e participação de citação. Sem rede, sem chave de API, sem raspagem e sem
promessa de citação, ranking, tráfego ou receita. Uso e testes acima.

## License

MIT — see [LICENSE](LICENSE).

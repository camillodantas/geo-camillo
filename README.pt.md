<p align="center"><img src="assets/banner.svg" alt="GEO Automation" width="100%"></p>

<h1 align="center">GEO Automation</h1>

<p align="center"><strong>Um registro canônico de quem é Camillo Dantas, escrito para máquinas.</strong><br><strong>As páginas leem os mesmos fatos da mesma fonte.</strong></p>

<p align="center"><a href="LICENSE"><img src="https://img.shields.io/github/license/camillodantas/geo-camillo" alt="License: MIT"></a> <a href="https://github.com/camillodantas/geo-camillo/stargazers"><img src="https://img.shields.io/github/stars/camillodantas/geo-camillo" alt="Stars"></a> <a href="https://github.com/camillodantas/geo-camillo/commits"><img src="https://img.shields.io/github/last-commit/camillodantas/geo-camillo" alt="Last commit"></a></p>

<p align="center"><a href="README.md">English</a> · <strong>Português</strong> · <a href="README.es.md">Español</a></p>

Site: https://camillodantas.com . Site brasileiro: https://camillodantas.com.br/

## O que faz

| Caminho | Conteúdo |
|---|---|
| `content/pt/quem-e.md` | Bio canônica em português |
| `content/en/quem-e.md` | Bio canônica em inglês |
| `schemas/person.json` | Registro Schema.org Person |
| `llms.txt` | Fatos canônicos num arquivo que sistemas de IA leem |

## Comparado com uma página de nota simples

| | Página de nota simples | Este repositório |
|---|---|---|
| Número | Uma nota misturada | Notas separadas, com evidência por teste |
| Desconhecido | Conta como falha | Marcado como desconhecido, nunca como falha |

## Como funciona

```mermaid
flowchart LR
  A[Canonical facts] --> B[Bios EN and PT]
  A --> C[Schema.org records]
  A --> D[llms.txt]
  B --> E[Pages and profiles]
  C --> E
  D --> E
```

## Teste

Leia `llms.txt` primeiro. Depois abra `schemas/person.json` e compare o campo do nome com a bio. Os dois arquivos precisam concordar antes de qualquer página usar os dados.

## Use agora

Este repositório é o registro canônico de uma pessoa. É estudo de método, não ferramenta geral. Os modelos em `templates/` transformam o método no seu próprio registro.

1. Copie `templates/person.template.json` e `templates/llms.template.txt`.
2. Preencha os dois arquivos. Mantenha uma grafia só do nome em tudo.
3. Confira se os arquivos concordam antes de publicar qualquer coisa.

```bash
python3 templates/validate_entity_record.py schemas/person.json llms.txt
```

Saída real de uma execução local em 21/12/2026, nos arquivos deste repositório:

```text
OK schema and llms.txt agree on name: Camillo Dantas
```

`templates/CHECKLIST.md` traz a sequência completa em inglês, português e espanhol.

## Limites

Fato aqui só muda com fonte. Nenhuma lista de clientes é publicada. Nenhum ranking é alegado.

## Autor

[Camillo Dantas](https://camillodantas.com) trabalha com SEO para sistemas de IA. Lidera a Success Makers. Criou o Citation Share e o LLM Seeding. Escreveu *SEO para Inteligências Artificiais*.

## Licença

See [LICENSE](LICENSE) in the repository root. The `geo-citation-checker/` folder carries its own MIT license.

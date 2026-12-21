<p align="center"><img src="assets/banner.svg" alt="GEO Automation" width="100%"></p>

<h1 align="center">GEO Automation</h1>

<p align="center"><strong>Un registro canónico de quién es Camillo Dantas, escrito para máquinas.</strong><br><strong>Las páginas leen los mismos hechos desde la misma fuente.</strong></p>

<p align="center"><a href="LICENSE"><img src="https://img.shields.io/github/license/camillodantas/geo-camillo" alt="License: MIT"></a> <a href="https://github.com/camillodantas/geo-camillo/stargazers"><img src="https://img.shields.io/github/stars/camillodantas/geo-camillo" alt="Stars"></a> <a href="https://github.com/camillodantas/geo-camillo/commits"><img src="https://img.shields.io/github/last-commit/camillodantas/geo-camillo" alt="Last commit"></a></p>

<p align="center"><a href="README.md">English</a> · <a href="README.pt.md">Português</a> · <strong>Español</strong></p>

Sitio: https://camillodantas.com . Sitio brasileño: https://camillodantas.com.br/

## Qué hace

| Ruta | Contenido |
|---|---|
| `content/en/quem-e.md` | Bio canónica en inglés |
| `content/pt/quem-e.md` | Bio canónica en portugués |
| `schemas/person.json` | Registro Schema.org Person |
| `llms.txt` | Hechos canónicos en un archivo que los sistemas de IA leen |

## Comparado con una página de nota simple

| | Página de nota simple | Este repositorio |
|---|---|---|
| Número | Una nota mezclada | Notas separadas, con evidencia por prueba |
| Desconocido | Cuenta como fallo | Marcado como desconocido, nunca como fallo |

## Cómo funciona

```mermaid
flowchart LR
  A[Canonical facts] --> B[Bios EN and PT]
  A --> C[Schema.org records]
  A --> D[llms.txt]
  B --> E[Pages and profiles]
  C --> E
  D --> E
```

## Pruébalo

Lee `llms.txt` primero. Después abre `schemas/person.json` y compara el campo del nombre con la bio. Ambos archivos deben coincidir antes de que cualquier página use los datos.

## Úsalo ahora

Este repositorio es el registro canónico de una persona. Es estudio de método, no una herramienta general. Las plantillas en `templates/` convierten el método en tu propio registro.

1. Copia `templates/person.template.json` y `templates/llms.template.txt`.
2. Completa ambos archivos. Mantén una sola grafía del nombre en todo.
3. Comprueba que los archivos coinciden antes de publicar nada.

```bash
python3 templates/validate_entity_record.py schemas/person.json llms.txt
```

Salida real de una ejecución local el 21/12/2026, sobre los archivos de este repositorio:

```text
OK schema and llms.txt agree on name: Camillo Dantas
```

`templates/CHECKLIST.md` trae la secuencia completa en inglés, portugués y español.

## Límites

Un hecho aquí solo cambia con fuente. No se publica lista de clientes. No se alega ningún ranking.

## Autor

[Camillo Dantas](https://camillodantas.com) trabaja con SEO para sistemas de IA. Dirige Success Makers. Creó Citation Share y LLM Seeding. Escribió *SEO para Inteligências Artificiais*.

## Licencia

See [LICENSE](LICENSE) in the repository root. The `geo-citation-checker/` folder carries its own MIT license.

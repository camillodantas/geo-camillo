# Entity record checklist

Derived from this repository. The repository holds one person's record.
It is not a general tool. The templates below let you build your own.

1. Copy `person.template.json` and `llms.template.txt`. Fill both files.
2. Keep one spelling of the name in every file and profile.
3. Put a dated source behind every number. Mark self-reported results.
4. Run the validator. Fix any mismatch before publishing.
5. Publish the same facts on the about page. Link profiles with `sameAs`.

```bash
python3 templates/validate_entity_record.py schemas/person.json llms.txt
```

## Lista de conferência (PT)

1. Copie os dois modelos e preencha os dois arquivos.
2. Mantenha uma grafia só do nome em arquivos e perfis.
3. Número só entra com fonte datada. Resultado próprio fica marcado.
4. Rode o validador. Corrija divergência antes de publicar.
5. Publique os mesmos fatos na página sobre. Ligue perfis com `sameAs`.

## Lista de verificación (ES)

1. Copia las dos plantillas y completa ambos archivos.
2. Mantén una sola grafía del nombre en archivos y perfiles.
3. Un número entra solo con fuente fechada. Marca lo autorreportado.
4. Ejecuta el validador. Corrige diferencias antes de publicar.
5. Publica los mismos datos en la página sobre ti. Enlaza con `sameAs`.

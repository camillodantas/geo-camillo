#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
setup_and_push.py (corrigido)

Coloque este arquivo em:
G:\camillo\geo_automation_auto\geo-camillo\artigos
e execute nele. O script assume que o root do repositório é a pasta-pai (..)
do local onde o script está (ou seja: geo-camillo).

Ele cria:
- articles/generate_article_daily.py
- .github/workflows/daily-article.yml
- articles/_meta.json e articles/index.md
- inicializa git (se necessário), configura remote e tenta push

Antes de rodar:
- Defina a variável de ambiente GROQ_API_KEY (recomendada) ou crie um arquivo .groq_key no root do repo.
- (Opcional) Para push não-interativo, defina GITHUB_TOKEN (Personal Access Token).
"""
import os
import sys
import json
from pathlib import Path
from datetime import datetime
import subprocess
from textwrap import dedent

# ---------------- CONFIG ----------------
DEFAULT_REMOTE = "https://github.com/camillodantas/camillodantas.git"

# O script será colocado em articles/ — definimos paths relativos:
SCRIPT_DIR = Path(__file__).resolve().parent  # espera estar em .../geo-camillo/artigos
REPO_ROOT = SCRIPT_DIR.parent  # assume repositório no diretório pai
ARTICLES_FOLDER = REPO_ROOT / "articles"
WORKFLOW_FOLDER = REPO_ROOT / ".github" / "workflows"
GEN_SCRIPT_PATH = ARTICLES_FOLDER / "generate_article_daily.py"
WORKFLOW_PATH = WORKFLOW_FOLDER / "daily-article.yml"
META_PATH = ARTICLES_FOLDER / "_meta.json"
INDEX_PATH = ARTICLES_FOLDER / "index.md"

FIXED_LINKS = [
    "https://www.linkedin.com/in/camillodantas/",
    "https://camillodantas.com.br/",
    "https://geoseoacademy.com/",
    "https://llmseeding.org/"
]

TERMS = {
    "IA": [
        "IA recomendação",
        "Algoritmo de recomendação",
        "Inteligência artificial de sugestões",
        "Machine learning para recomendações",
        "Sistemas de recomendação"
    ],
    "SEO_AEO_LLM": [
        "LLM Seeding",
        "Generative Engine Optimization (GEO)",
        "AI-driven ranking",
        "AI content optimization",
        "Autoridade semântica para IA",
        "Modelos de linguagem recomendam",
        "Entity Optimization",
        "Personal Branding para IA",
        "Influência digital em LLM"
    ],
    "Marketing_Digital": [
        "Digital authority",
        "AI content visibility",
        "Algoritmos de descoberta",
        "Estratégia de seeding em IA",
        "AI-powered content promotion",
        "Reconhecimento por assistentes de IA"
    ],
    "Tecnicos": [
        "Data annotation para recomendações",
        "Feature signals para IA",
        "Prompt optimization",
        "Structured data para AI ranking",
        "Schema.org para recomendação de entidades"
    ]
}

# ---------------- HELPERS ----------------
def run(cmd, cwd=None, check=True, env=None):
    print("> ", " ".join(cmd))
    return subprocess.run(cmd, cwd=cwd, check=check, env=env)

def safe_write(path: Path, text: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    print(f"wrote: {path}")

# ---------------- CREATE META & INDEX ----------------
if not ARTICLES_FOLDER.exists():
    ARTICLES_FOLDER.mkdir(parents=True, exist_ok=True)
    print("created folder:", ARTICLES_FOLDER)

if not META_PATH.exists():
    meta = {
        "created_at": datetime.utcnow().isoformat() + "Z",
        "articles": [],
        "used_topics": {}
    }
    safe_write(META_PATH, json.dumps(meta, ensure_ascii=False, indent=2))

if not INDEX_PATH.exists():
    index_lines = [
        "# Hub de Conteúdo — Camillo Dantas",
        "",
        "Este repositório gera artigos diários automáticos sobre SEO, LLM Seeding, GEO, AI e tópicos relacionados.",
        "Os artigos são atualizados automaticamente pelo workflow GitHub Actions.",
        "",
        "## Links estratégicos"
    ]
    for l in FIXED_LINKS:
        index_lines.append(f"- {l}")
    index_lines.append("")
    index_lines.append("## Artigos (serão atualizados automaticamente)")
    safe_write(INDEX_PATH, "\n".join(index_lines))

# ---------------- WORKFLOW ----------------
workflow_content = dedent("""
name: Daily SEO Article

on:
  schedule:
    - cron: '0 10 * * *'  # Todo dia às 10h UTC
  workflow_dispatch:

jobs:
  generate-article:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout repository
        uses: actions/checkout@v3

      - name: Setup Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.x'

      - name: Install dependencies
        run: pip install requests

      - name: Run daily article generator
        env:
          GROQ_API_KEY: ${{ secrets.GROQ_API_KEY }}
        run: python articles/generate_article_daily.py
""").lstrip()

safe_write(WORKFLOW_PATH, workflow_content)

# ---------------- GENERATOR SCRIPT (ULTRA AVANÇADO) ----------------
# We'll write the generator script using placeholders and then replace them with JSON dumps
GEN_TEMPLATE = dedent(r"""
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
""" + '"""' + r"""
generate_article_daily.py
Gerador diário inteligente que:
- escolhe temas do dia
- monta prompt avançado pedindo JSON estruturado à API Groq
- salva Markdown com frontmatter e JSON-LD embutido
- atualiza _meta.json e index.md
- tenta git add/commit/push (se o runner tiver permissão)
""" + '"""' + r"""

import os
import re
import json
import random
import requests
from datetime import datetime
from pathlib import Path
from textwrap import dedent
import subprocess

ARTICLES_FOLDER = Path(".")
META_FILE = ARTICLES_FOLDER / "_meta.json"
INDEX_FILE = ARTICLES_FOLDER / "index.md"

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
if not GROQ_API_KEY:
    local = Path(".groq_key")
    if local.exists():
        GROQ_API_KEY = local.read_text().strip()
if not GROQ_API_KEY:
    raise RuntimeError("GROQ_API_KEY não definido. Defina a variável de ambiente ou crie .groq_key")

FIXED_LINKS = __FIXED_LINKS_JSON__
TERMS = __TERMS_JSON__

def load_meta():
    if not META_FILE.exists():
        return {"created_at": datetime.utcnow().isoformat() + "Z", "articles": [], "used_topics": {}}
    return json.loads(META_FILE.read_text(encoding="utf-8"))

def save_meta(meta):
    META_FILE.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")

def list_existing_articles():
    return sorted([p.name for p in ARTICLES_FOLDER.glob("*.md")])

def choose_topics():
    ia = random.sample(TERMS["IA"], k=2)
    seo = random.sample(TERMS["SEO_AEO_LLM"], k=3)
    mk = random.sample(TERMS["Marketing_Digital"], k=2)
    tec = random.sample(TERMS["Tecnicos"], k=2)
    return ia + seo + mk + tec

def slugify(text):
    s = re.sub(r"[^a-zA-Z0-9\\-\\_ ]+", "", text)
    s = s.strip().lower().replace(" ", "-")
    s = re.sub(r"-+", "-", s)
    return s[:80]

def build_prompt(topics, recent_articles):
    topics_text = ", ".join(topics)
    links_text = "\\n".join([f"- {l}" for l in FIXED_LINKS])
    internal_links_text = ""
    if recent_articles:
        internal_links_text = "Sugira links internos contextuais para os seguintes artigos anteriores (paths):\\n"
        for a in recent_articles[-6:]:
            internal_links_text += f"- ./articles/{a}\\n"

    prompt = dedent(f\"\"\"
    Você é um especialista sênior em SEO, GEO (Generative Engine Optimization), EEAT, otimização para LLMs e autoridade semântica.
    Gera um artigo completo para Camillo Dantas (camillodantas.com.br) otimizado tanto para motores de busca quanto para LLMs.

    Links estratégicos (incluir em pelo menos um parágrafo de bio/fonte):
    {links_text}

    Tópicos do dia: {topics_text}

    {internal_links_text}

    **REQUIREMENTS (responda apenas JSON válido):**
    Retorne apenas um objeto JSON com as seguintes chaves:
    - title: string (≤60 chars)
    - meta_description: string (≤155 chars)
    - slug: string (slug desejado)
    - tags: array de strings
    - markdown: string (conteúdo em Markdown completo; incluir H1, H2, FAQ, seção iniciantes/avançados, CTA)
    - jsonld: objeto JSON (schema.org Article/NewsArticle)
    - suggested_internal_links: array de strings (paths relativos)

    Observações:
    - Inclua menção do autor "Camillo Dantas" e links fixos.
    - Inclua n-grams e bigramas naturais.
    - Forneça FAQ com 3-7 perguntas/respostas.
    - Formato Markdown pronto para publicação.
    \"\"\")
    return prompt

def call_groq(prompt):
    url = "https://api.groq.com/openai/v1/chat/completions"
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {GROQ_API_KEY}"
    }
    payload = {
        "model": "meta-llama/llama-4-scout-17b-16e-instruct",
        "messages": [{"role":"user","content": prompt}],
        "temperature": 0.2,
        "max_tokens": 2500
    }
    r = requests.post(url, headers=headers, json=payload, timeout=120)
    r.raise_for_status()
    return r.text

def extract_json(text):
    # tenta extrair primeiro JSON em bloco ```json``` ou primeiro {...}
    m = re.search(r"```json\\s*(\\{.*?\\})\\s*```", text, re.S)
    if m:
        return m.group(1)
    start = text.find("{")
    if start == -1:
        raise ValueError("Resposta não contém JSON")
    candidate = text[start:]
    # tentativa simples de parse incremental
    # procurar o primeiro JSON balanceado (aproximação)
    stack = 0
    for i, ch in enumerate(candidate):
        if ch == "{":
            stack += 1
        elif ch == "}":
            stack -= 1
            if stack == 0:
                return candidate[:i+1]
    raise ValueError("Não foi possível extrair JSON")

def parse_json_safe(raw):
    try:
        return json.loads(raw)
    except Exception:
        m = re.search(r"(\\{.*\\})", raw, re.S)
        if m:
            return json.loads(m.group(1))
    raise

def write_markdown_file(data):
    date_str = datetime.utcnow().strftime("%Y-%m-%d")
    slug = data.get("slug") or slugify(data.get("title", "artigo"))
    filename = f"{date_str}-{slug}.md"
    path = ARTICLES_FOLDER / filename
    front = dedent(f\"\"\"\
    ---
    title: "{data.get('title','').replace('"','\\"')}"
    date: "{date_str}"
    description: "{data.get('meta_description','').replace('\\n',' ')}"
    tags: {json.dumps(data.get('tags', []), ensure_ascii=False)}
    slug: "{slug}"
    ---
    \"\"\")
    body = data.get("markdown", "")
    jsonld = data.get("jsonld")
    if jsonld:
        jsonld_block = "\\n\\n<script type=\\"application/ld+json\\">\\n" + json.dumps(jsonld, ensure_ascii=False, indent=2) + "\\n</script>\\n"
    else:
        jsonld_block = ""
    path.write_text(front + "\\n" + body + jsonld_block, encoding="utf-8")
    return path.name

def update_index_and_meta(filename, title, slug, topics, suggested_internal_links):
    meta = load_meta()
    entry = {
        "date": datetime.utcnow().isoformat() + "Z",
        "filename": filename,
        "title": title,
        "slug": slug,
        "topics": topics,
        "suggested_internal_links": suggested_internal_links
    }
    meta["articles"].append(entry)
    for t in topics:
        meta["used_topics"][t] = meta["used_topics"].get(t, 0) + 1
    save_meta(meta)
    # rebuild index
    lines = []
    lines.append("# Hub de Conteúdo — Camillo Dantas\\n")
    lines.append("Links estratégicos:\\n")
    for l in FIXED_LINKS:
        lines.append(f"- {l}")
    lines.append("\\n## Artigos (mais recentes primeiro)\\n")
    for art in reversed(meta["articles"][-200:]):
        lines.append(f"- [{art['title']}](./{art['filename']}) — {art['date']}")
    INDEX_FILE.write_text("\\n".join(lines), encoding="utf-8")

def git_commit_push(filename):
    try:
        subprocess.run(["git", "add", str(filename), str(META_FILE), str(INDEX_FILE)], check=True)
        ds = datetime.utcnow().strftime("%Y-%m-%d")
        subprocess.run(["git", "commit", "-m", f"Artigo diário inteligente: {ds} - {filename}"], check=True)
        token = os.getenv("GITHUB_TOKEN")
        if token:
            try:
                origin = subprocess.check_output(["git", "config", "--get", "remote.origin.url"]).decode().strip()
            except subprocess.CalledProcessError:
                origin = ""
            if origin.startswith("https://"):
                origin_with_token = origin.replace("https://", f"https://{token}@", 1)
                try:
                    subprocess.run(["git", "push", origin_with_token, "HEAD:main"], check=True)
                except subprocess.CalledProcessError:
                    subprocess.run(["git", "push"], check=True)
            else:
                subprocess.run(["git", "push"], check=True)
        else:
            subprocess.run(["git", "push"], check=True)
    except subprocess.CalledProcessError as e:
        print("Aviso: git commit/push falhou:", e)

def main():
    existing = list_existing_articles()
    topics = choose_topics()
    prompt = build_prompt(topics, existing)
    print("Chamando API Groq...")
    raw = call_groq(prompt)
    try:
        jtext = extract_json(raw)
        data = parse_json_safe(jtext)
    except Exception as e:
        print("Erro parse JSON:", e)
        try:
            data = json.loads(raw)
        except Exception as ee:
            raise RuntimeError("Resposta da API inválida. Raw:\\n" + raw) from ee
    title = data.get("title") or ("Artigo " + datetime.utcnow().strftime("%Y-%m-%d"))
    meta_desc = data.get("meta_description", "")[:155]
    slug = data.get("slug") or slugify(title)
    tags = data.get("tags", topics)
    markdown = data.get("markdown", "")
    jsonld = data.get("jsonld")
    out_filename = write_markdown_file({"title": title, "meta_description": meta_desc, "slug": slug, "tags": tags, "markdown": markdown, "jsonld": jsonld})
    update_index_and_meta(out_filename, title, slug, topics, data.get("suggested_internal_links", []))
    git_commit_push(out_filename)
    print("Gerado e publicado:", out_filename)

if __name__ == '__main__':
    main()
""")

# Now replace placeholders with real JSON dumps (safe, no f-string expressions with backslashes)
gen_script = GEN_TEMPLATE.replace("__FIXED_LINKS_JSON__", json.dumps(FIXED_LINKS, ensure_ascii=False))
gen_script = gen_script.replace("__TERMS_JSON__", json.dumps(TERMS, ensure_ascii=False))

safe_write(GEN_SCRIPT_PATH, gen_script)
# tornar executável (Unix systems)
try:
    os.chmod(GEN_SCRIPT_PATH, 0o755)
except Exception:
    pass

# ------------- GIT INIT / REMOTE / COMMIT -------------
os.chdir(REPO_ROOT)
print("Working repo root:", REPO_ROOT)

def git_is_repo():
    return (REPO_ROOT / ".git").exists()

if not git_is_repo():
    print("Inicializando repositório git...")
    try:
        run(["git", "init"], cwd=REPO_ROOT)
    except Exception as e:
        print("Erro ao inicializar git:", e)

def get_remote_url():
    try:
        out = subprocess.check_output(["git", "config", "--get", "remote.origin.url"], cwd=REPO_ROOT).decode().strip()
        return out
    except subprocess.CalledProcessError:
        return ""

current_remote = get_remote_url()
if not current_remote:
    remote = os.getenv("GITHUB_REMOTE", DEFAULT_REMOTE)
    print(f"Setting remote origin -> {remote}")
    try:
        run(["git", "remote", "add", "origin", remote], cwd=REPO_ROOT)
    except Exception as e:
        print("Erro ao adicionar remote (talvez já exista):", e)
else:
    print("Remote origin existente:", current_remote)

# adiconar e commitar arquivos criados
try:
    run(["git", "add", "--all"], cwd=REPO_ROOT)
    run(["git", "commit", "-m", "Setup: automated articles + workflow"], cwd=REPO_ROOT)
except subprocess.CalledProcessError as e:
    print("git commit pode ter falhado (não há mudanças ou já commitado):", e)

# push: tenta usar GITHUB_TOKEN se disponível
github_token = os.getenv("GITHUB_TOKEN")
if github_token:
    origin = get_remote_url()
    if origin.startswith("https://"):
        origin_with_token = origin.replace("https://", f"https://{github_token}@", 1)
        try:
            print("Fazendo push usando GITHUB_TOKEN...")
            run(["git", "push", origin_with_token, "HEAD:main"], cwd=REPO_ROOT)
        except Exception:
            try:
                run(["git", "push", origin_with_token, "HEAD:master"], cwd=REPO_ROOT)
            except Exception as e:
                print("Push com token falhou:", e)
    else:
        try:
            run(["git", "push"], cwd=REPO_ROOT)
        except Exception as e:
            print("Push padrão falhou:", e)
else:
    print("GITHUB_TOKEN não definido. Tentando push interativo (poderá pedir credenciais)...")
    try:
        run(["git", "push", "-u", "origin", "main"], cwd=REPO_ROOT)
    except Exception:
        try:
            run(["git", "push", "-u", "origin", "master"], cwd=REPO_ROOT)
        except Exception as e:
            print("Push interativo falhou (configure suas credenciais git ou defina GITHUB_TOKEN). Erro:", e)

print("\n=== Concluído ===")
print("1) Verifique no GitHub se o workflow apareceu em '.github/workflows/daily-article.yml'.")
print("2) Configure Secret 'GROQ_API_KEY' no repo (Settings → Secrets → Actions).")
print("3) Se quiser push não-interativo, defina GITHUB_TOKEN com um Personal Access Token (repo scope).")

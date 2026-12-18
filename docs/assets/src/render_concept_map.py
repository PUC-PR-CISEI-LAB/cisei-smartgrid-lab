#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Gera o mapa de conceitos da base de conhecimento a partir dos metadados das notas.

Cada nota em docs/wiki/<domínio>/<id>.md declara, no front matter YAML, seu tipo,
domínio, resumo, ligações tipadas e chaves bibliográficas. Este script valida esses
metadados e escreve o corpo PlantUML do diagrama (docs/assets/src/_concept-map.iuml) e a
página docs/wiki/concept-map.md (figura, legenda e índice).

Uso:
    python docs/assets/src/render_concept_map.py            # regenera o mapa
    python docs/assets/src/render_concept_map.py --check    # falha se o mapa estiver desatualizado
    python docs/assets/src/render_concept_map.py --strict   # avisos também falham
    python docs/assets/src/render_concept_map.py --render <plantuml.jar>
                                                            # regenera e grava os SVG claro e escuro

Dependências: PyYAML; Java e plantuml.jar para --render.
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[3]
WIKI = ROOT / "docs" / "wiki"
BIB = ROOT / "docs" / "bibliography.bib"
OUT = WIKI / "concept-map.md"
SRC = ROOT / "docs" / "assets" / "src"
BODY = SRC / "_concept-map.iuml"
FIGURE = "concept-map"

DOMAINS = {
    "foundations": "Fundamentos",
    "experimentation": "Experimentação",
    "data-and-evidence": "Dados e evidência",
    "intelligence": "Inteligência e autonomia",
    "networking": "Redes",
    "security": "Segurança",
}

# Tipo da nota -> (elemento PlantUML, rótulo da legenda, forma na legenda).
TYPES = {
    "overview": ("card", "Panorama de um domínio", "cartão"),
    "concept": ("rectangle", "Conceito", "retângulo"),
    "method": ("storage", "Método", "cápsula"),
    "technology": ("collections", "Tecnologia", "retângulo empilhado"),
}

# Tipo de ligação -> (seta PlantUML, rótulo, simétrica, leitura na legenda).
LINKS = {
    "depends_on": ("-->", "pressupõe", False, "A pressupõe B: compreender A exige B."),
    "part_of": ("-->", "parte de", False, "A é componente de B."),
    "specializes": ("-->", "é um tipo de", False, "A é caso particular de B."),
    "evaluates": ("-[bold]->", "avalia", False, "O método A é usado para avaliar B."),
    "alternative_to": ("<-->", "alternativa a", True, "A e B resolvem o mesmo problema por caminhos distintos."),
    "related": ("..", "relaciona-se", True, "Relação fraca, sem semântica adicional."),
}

REQUIRED = ("id", "title", "type", "domain", "summary")
MD_LINK = re.compile(r"\]\(([^)#\s]+\.md)(?:#[^)]*)?\)")


def read_front_matter(path: Path) -> tuple[dict | None, str]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---\n", 4)
    if end < 0:
        return None, text
    return yaml.safe_load(text[4:end]) or {}, text[end + 5:]


def bib_keys() -> set[str]:
    return set(re.findall(r"^@\w+\{([^,\s]+),", BIB.read_text(encoding="utf-8"), re.M))


def load_notes(errors: list[str]) -> dict[str, dict]:
    notes: dict[str, dict] = {}
    for path in sorted(WIKI.glob("*/*.md")):
        rel = path.relative_to(ROOT).as_posix()
        meta, body = read_front_matter(path)
        if meta is None:
            errors.append(f"{rel}: sem front matter")
            continue
        missing = [k for k in REQUIRED if not meta.get(k)]
        if missing:
            errors.append(f"{rel}: campos obrigatórios ausentes: {', '.join(missing)}")
            continue
        if meta["id"] != path.stem:
            errors.append(f"{rel}: id '{meta['id']}' difere do nome do arquivo")
        if meta["domain"] != path.parent.name:
            errors.append(f"{rel}: domínio '{meta['domain']}' difere da pasta")
        if meta["domain"] not in DOMAINS:
            errors.append(f"{rel}: domínio '{meta['domain']}' não registrado em DOMAINS")
        if meta["type"] not in TYPES:
            errors.append(f"{rel}: tipo '{meta['type']}' fora do vocabulário {sorted(TYPES)}")
        if meta["id"] in notes:
            errors.append(f"{rel}: id duplicado '{meta['id']}'")
        meta["_path"], meta["_body"] = path, body
        notes[meta["id"]] = meta
    return notes


def validate(notes: dict[str, dict], errors: list[str], warnings: list[str]) -> list[tuple[str, str, str]]:
    keys = bib_keys()
    by_path = {n["_path"].resolve(): nid for nid, n in notes.items()}
    edges: set[tuple[str, str, str]] = set()
    declared: dict[str, set[str]] = {nid: set() for nid in notes}
    for nid, note in notes.items():
        rel = note["_path"].relative_to(ROOT).as_posix()
        for kind, targets in (note.get("links") or {}).items():
            if kind not in LINKS:
                errors.append(f"{rel}: tipo de ligação '{kind}' fora do vocabulário {sorted(LINKS)}")
                continue
            for target in targets or []:
                if target == nid:
                    errors.append(f"{rel}: ligação para si mesma ({kind})")
                elif target not in notes:
                    errors.append(f"{rel}: ligação {kind} para nota inexistente '{target}'")
                else:
                    declared[nid].add(target)
                    a, b = (nid, target) if not LINKS[kind][2] else tuple(sorted((nid, target)))
                    edges.add((a, kind, b))
        for key in note.get("references") or []:
            if key not in keys:
                warnings.append(f"{rel}: referência '{key}' ausente de docs/bibliography.bib")
    # Toda ligação declarada aparece no texto; um link no texto basta estar declarado
    # em qualquer sentido, para que a nota de destino possa apontar de volta.
    for nid, note in notes.items():
        rel = note["_path"].relative_to(ROOT).as_posix()
        in_body = {
            by_path[p]
            for m in MD_LINK.finditer(note["_body"])
            if (p := (note["_path"].parent / m.group(1)).resolve()) in by_path and by_path[p] != nid
        }
        for target in sorted(declared[nid] - in_body):
            warnings.append(f"{rel}: ligação para '{target}' declarada nos metadados, mas sem link no texto")
        for target in sorted(t for t in in_body - declared[nid] if nid not in declared[t]):
            warnings.append(f"{rel}: link no texto para '{target}' sem ligação tipada em nenhum sentido")
    return sorted(edges)


def node_ref(nid: str) -> str:
    return nid.replace("-", "_")


def label(text: str) -> str:
    return text.replace('"', "'")


def render_body(notes: dict[str, dict], edges: list[tuple[str, str, str]]) -> str:
    out = [
        "' SPDX-License-Identifier: CC-BY-4.0",
        "' Gerado por docs/assets/src/render_concept_map.py a partir dos metadados das notas.",
        "' Não editar manualmente.",
        "top to bottom direction",
        "<style>",
        "document {",
        "  Margin 22 10 10 10",
        "}",
        "</style>",
    ]
    for domain, title in DOMAINS.items():
        members = sorted(nid for nid, n in notes.items() if n["domain"] == domain)
        if not members:
            continue
        out.append(f'package "{label(title)}" as {node_ref(domain)} {{')
        for nid in members:
            element = TYPES[notes[nid]["type"]][0]
            out.append(f'  {element} "{label(notes[nid]["title"])}" as {node_ref(nid)}')
        out.append("}")
    for a, kind, b in edges:
        arrow, text, _, _ = LINKS[kind]
        # A ligação fraca já é identificada pela linha tracejada; sem rótulo, o mapa fica legível.
        suffix = "" if kind == "related" else f" : {text}"
        out.append(f"{node_ref(a)} {arrow} {node_ref(b)}{suffix}")
    return "\n".join(out) + "\n"


def render(notes: dict[str, dict], edges: list[tuple[str, str, str]]) -> str:
    img = f"../assets/img/{FIGURE}"
    alt = "Mapa de conceitos: notas da base de conhecimento agrupadas por domínio e suas ligações tipadas"
    out = [
        "<!-- Gerado por docs/assets/src/render_concept_map.py a partir dos metadados das notas. Não editar manualmente. -->",
        "# Mapa de conceitos",
        "",
        "> Grafo das notas da base de conhecimento e de suas ligações tipadas. O mapa é",
        "> derivado dos metadados de cada nota; para alterá-lo, edite a nota e regenere.",
        "",
        '<p align="center">',
        '  <picture class="github-mode-only">',
        f'    <source media="(prefers-color-scheme: dark)" srcset="{img}-dark.svg">',
        f'    <img src="{img}-light.svg" alt="{alt}">',
        "  </picture>",
        f'  <img class="obsidian-light-only" width="0" height="0" src="{img}-light.svg" alt="{alt}">',
        f'  <img class="obsidian-dark-only" width="0" height="0" src="{img}-dark.svg" alt="{alt}">',
        "</p>",
        "",
        "Fonte: [_concept-map.iuml](../assets/src/_concept-map.iuml)",
    ]
    out += ["", "## Legenda", "", "| Forma | Tipo de nota |", "| --- | --- |"]
    out += [f"| {TYPES[t][2]} | {TYPES[t][1]} |" for t in TYPES]
    out += ["", "| Ligação | Leitura |", "| --- | --- |"]
    out += [f"| `{k}` — {v[1]} | {v[3]} |" for k, v in LINKS.items()]
    out += ["", "No diagrama, a ligação `related` é a linha tracejada sem rótulo; as demais trazem o rótulo da tabela."]
    out += ["", "## Índice", "", "| Nota | Tipo | Domínio | Resumo |", "| --- | --- | --- | --- |"]
    for domain, title in DOMAINS.items():
        for nid in sorted(nid for nid, n in notes.items() if n["domain"] == domain):
            n = notes[nid]
            summary = " ".join(str(n["summary"]).split())
            out.append(f"| [{n['title']}]({domain}/{nid}.md) | {TYPES[n['type']][1]} | {title} | {summary} |")
    return "\n".join(out) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="não escreve; falha se o mapa estiver desatualizado")
    parser.add_argument("--strict", action="store_true", help="trata avisos como erros")
    parser.add_argument("--render", metavar="PLANTUML_JAR", help="grava também os SVG claro e escuro")
    args = parser.parse_args()
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")

    errors: list[str] = []
    warnings: list[str] = []
    notes = load_notes(errors)
    edges = validate(notes, errors, warnings)
    for w in warnings:
        print(f"aviso: {w}", file=sys.stderr)
    for e in errors:
        print(f"erro: {e}", file=sys.stderr)
    if errors or (args.strict and warnings):
        return 1

    outputs = {OUT: render(notes, edges), BODY: render_body(notes, edges)}
    if args.check:
        stale = [p for p, c in outputs.items() if (p.read_text(encoding="utf-8") if p.exists() else "") != c]
        for p in stale:
            print(f"erro: {p.relative_to(ROOT).as_posix()} desatualizado; regenere o mapa", file=sys.stderr)
        if stale:
            return 1
        print(f"ok: {len(notes)} notas, {len(edges)} ligações")
        return 0
    for path, content in outputs.items():
        path.write_text(content, encoding="utf-8", newline="\n")
    print(f"escrito {OUT.relative_to(ROOT).as_posix()} e {BODY.relative_to(ROOT).as_posix()}: "
          f"{len(notes)} notas, {len(edges)} ligações, {len(warnings)} avisos")
    if args.render:
        sources = [str(SRC / f"{FIGURE}-{theme}.puml") for theme in ("light", "dark")]
        cmd = ["java", "-jar", args.render, "-tsvg", "-charset", "UTF-8", "-o", "../img", *sources]
        if subprocess.run(cmd, cwd=SRC).returncode != 0:
            print("erro: falha ao renderizar o mapa com o PlantUML", file=sys.stderr)
            return 1
        print(f"renderizados docs/assets/img/{FIGURE}-light.svg e {FIGURE}-dark.svg")
    else:
        print("lembrete: renderize os SVG com --render <plantuml.jar> antes do commit")
    return 0


if __name__ == "__main__":
    sys.exit(main())

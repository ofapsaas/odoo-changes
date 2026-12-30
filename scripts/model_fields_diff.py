#!/usr/bin/env python3
"""model_fields_diff.py — Campos de modelo (fields.*) agregados/eliminados entre dos refs git.

Lectura estática (AST) de los archivos de modelos indicados. No requiere Odoo corriendo.

Uso:
  python3 scripts/model_fields_diff.py <odoo-repo> origin/19.0-at-release 20.0 \
      odoo/addons/base/models addons/mail/models
"""
from __future__ import annotations

import argparse
import ast
import subprocess
import sys

FIELD_TYPES = {
    "Char", "Text", "Html", "Integer", "Float", "Monetary", "Boolean", "Date",
    "Datetime", "Selection", "Many2one", "One2many", "Many2many", "Binary",
    "Image", "Json", "Properties", "PropertiesDefinition", "Reference",
    "Many2oneReference",
}


def git(repo: str, *args: str) -> str:
    p = subprocess.run(["git", "-C", repo, *args], capture_output=True, text=True)
    if p.returncode != 0:
        raise RuntimeError(p.stderr.strip())
    return p.stdout


def list_py(repo: str, rev: str, path: str) -> list[str]:
    out = git(repo, "ls-tree", "-r", "--name-only", rev, "--", path)
    return [f for f in out.splitlines() if f.endswith(".py") and "/tests/" not in f]


def get_src(repo: str, rev: str, path: str) -> str | None:
    p = subprocess.run(["git", "-C", repo, "show", f"{rev}:{path}"], capture_output=True, text=True)
    return p.stdout if p.returncode == 0 else None


def field_kind(value: ast.AST) -> tuple[str, str] | None:
    """Devuelve (tipo, repr args) si value es una llamada fields.X(...) u objmayúscula(...)."""
    if not isinstance(value, ast.Call):
        return None
    f = value.func
    name = None
    if isinstance(f, ast.Attribute):
        name = f.attr
    elif isinstance(f, ast.Name):
        name = f.id
    if name not in FIELD_TYPES:
        return None
    return name, ast.unparse(value)[:160]


def model_fields(src: str) -> dict[str, dict[str, str]]:
    """{modelo: {campo: tipo}} — heurística: clase con _name o _inherit y fields.* a nivel clase."""
    tree = ast.parse(src)
    out: dict[str, dict[str, str]] = {}
    for node in tree.body:
        if not isinstance(node, ast.ClassDef):
            continue
        model = node.name
        explicit_name = None
        inherit = None
        fields_: dict[str, str] = {}
        for item in node.body:
            if isinstance(item, ast.Assign):
                for tgt in item.targets:
                    if isinstance(tgt, ast.Name):
                        if tgt.id == "_name" and isinstance(item.value, ast.Constant) and isinstance(item.value.value, str):
                            explicit_name = item.value.value
                        elif tgt.id == "_inherit":
                            if isinstance(item.value, ast.Constant) and isinstance(item.value.value, str):
                                inherit = item.value.value
                            elif isinstance(item.value, (ast.List, ast.Tuple)) and item.value.elts:
                                first = item.value.elts[0]
                                if isinstance(first, ast.Constant) and isinstance(first.value, str):
                                    inherit = first.value
                        fk = field_kind(item.value)
                        if fk:
                            fields_[tgt.id] = fk[0]
            elif isinstance(item, ast.AnnAssign) and isinstance(item.target, ast.Name):
                fk = field_kind(item.value) if item.value else None
                if fk:
                    fields_[item.target.id] = fk[0]
        if explicit_name:
            model = explicit_name
        elif inherit:
            model = inherit
        if fields_:
            out.setdefault(model, {}).update(fields_)
    return out


def collect(repo: str, rev: str, paths: list[str]) -> dict[str, dict[str, str]]:
    result: dict[str, dict[str, str]] = {}
    for path in paths:
        for f in list_py(repo, rev, path):
            src = get_src(repo, rev, f)
            if not src:
                continue
            try:
                mf = model_fields(src)
            except SyntaxError:
                continue
            for model, fields_ in mf.items():
                result.setdefault(model, {}).update(fields_)
    return result


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("repo")
    ap.add_argument("rev_a")
    ap.add_argument("rev_b")
    ap.add_argument("paths", nargs="+")
    args = ap.parse_args()

    a = collect(args.repo, args.rev_a, args.paths)
    b = collect(args.repo, args.rev_b, args.paths)

    removed: list[tuple[str, str, str]] = []
    added: list[tuple[str, str, str]] = []
    for model in sorted(set(a) | set(b)):
        fa, fb = a.get(model, {}), b.get(model, {})
        for name, kind in fa.items():
            if name not in fb:
                removed.append((model, name, kind))
        for name, kind in fb.items():
            if name not in fa:
                added.append((model, name, kind))

    print(f"# Campos de modelo — {args.rev_a} → {args.rev_b}")
    print(f"paths: {', '.join(args.paths)}")
    print(f"modelos: {len(a)} → {len(b)}; campos eliminados: {len(removed)}; agregados: {len(added)}\n")
    print(f"## Eliminados ({len(removed)})\n")
    for model, name, kind in removed:
        print(f"- `{model}.{name}` ({kind})")
    print(f"\n## Agregados ({len(added)})\n")
    for model, name, kind in added:
        print(f"- `{model}.{name}` ({kind})")


if __name__ == "__main__":
    main()

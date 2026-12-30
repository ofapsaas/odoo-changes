#!/usr/bin/env python3
"""api_diff.py — Diff AST de la API Python del framework Odoo entre dos refs git.

Uso:
  python3 scripts/api_diff.py <odoo-repo> origin/19.0-at-release 20.0 --out /tmp/api.md
"""
from __future__ import annotations

import argparse
import ast
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))


def git(repo: str, *args: str) -> str:
    p = subprocess.run(["git", "-C", repo, *args], capture_output=True, text=True)
    if p.returncode != 0:
        raise RuntimeError(p.stderr.strip())
    return p.stdout


def list_py(repo: str, rev: str, prefix: str, excludes: tuple[str, ...] = ()) -> list[str]:
    out = git(repo, "ls-tree", "-r", "--name-only", rev, "--", prefix)
    files = []
    for f in out.splitlines():
        if not f.endswith(".py"):
            continue
        if "/tests/" in f or f.startswith(prefix.rstrip("/") + "/tests/"):
            continue
        if any(f.startswith(e) for e in excludes):
            continue
        files.append(f)
    return sorted(files)


def get_src(repo: str, rev: str, path: str) -> str:
    return git(repo, "show", f"{rev}:{path}")


def sig_of(node) -> str:
    # argumentos sin anotaciones para reducir ruido
    a = node.args
    parts: list[str] = []
    posonly = [x.arg for x in a.posonlyargs]
    args = [x.arg for x in a.args]
    defaults = [None] * (len(args) - len(a.defaults)) + [ast.unparse(d) for d in a.defaults if d is not None]
    for i, name in enumerate(posonly):
        d = a.defaults[0] if False else None
        parts.append(name)
    if posonly:
        parts.append("/")
    for name, d in zip(args, defaults):
        parts.append(name + (f"={d}" if d not in (None, "None") and d is not None else ""))
    if a.vararg:
        parts.append("*" + a.vararg.arg)
    elif a.kwonlyargs:
        parts.append("*")
    for kw, d in zip(a.kwonlyargs, a.kw_defaults):
        parts.append(kw.arg + (f"={ast.unparse(d)}" if d is not None else ""))
    if a.kwarg:
        parts.append("**" + a.kwarg.arg)
    return "(" + ", ".join(parts) + ")"


def parse_api(src: str):
    """Devuelve {'funcs': {name: sig}, 'classes': {name: {'bases': str, 'methods': {name: sig}}}}."""
    tree = ast.parse(src)
    funcs: dict[str, str] = {}
    classes: dict[str, dict] = {}
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            funcs[node.name] = sig_of(node)
        elif isinstance(node, ast.ClassDef):
            methods = {}
            for item in node.body:
                if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    methods[item.name] = sig_of(item)
            bases = ", ".join(ast.unparse(b) for b in node.bases)
            classes[node.name] = {"bases": bases, "methods": methods}
    return {"funcs": funcs, "classes": classes}


def is_public(name: str) -> bool:
    return not name.startswith("_")


def diff_scope(repo: str, rev_a: str, rev_b: str, prefix: str,
               excludes: tuple[str, ...] = ()) -> dict:
    files_a = set(list_py(repo, rev_a, prefix, excludes))
    files_b = set(list_py(repo, rev_b, prefix, excludes))
    common = sorted(files_a & files_b)

    res = {
        "files_a": len(files_a),
        "files_b": len(files_b),
        "added_files": sorted(files_b - files_a),
        "removed_files": sorted(files_a - files_b),
        "changed_files": [],
        "funcs_added": [],
        "funcs_removed": [],
        "funcs_sig_changed": [],
        "classes_added": [],
        "classes_removed": [],
        "classes_sig_changed": [],
        "methods_added": [],
        "methods_removed": [],
        "methods_sig_changed": [],
    }
    for path in common:
        try:
            a = parse_api(get_src(repo, rev_a, path))
            b = parse_api(get_src(repo, rev_b, path))
        except SyntaxError as e:
            print(f"WARN syntax {path}: {e}", file=sys.stderr)
            continue
        changed = False

        fa, fb = a["funcs"], b["funcs"]
        for name in sorted(set(fb) - set(fa)):
            res["funcs_added"].append((path, name, fb[name]))
            changed = True
        for name in sorted(set(fa) - set(fb)):
            res["funcs_removed"].append((path, name, fa[name]))
            changed = True
        for name in sorted(set(fa) & set(fb)):
            if fa[name] != fb[name]:
                res["funcs_sig_changed"].append((path, name, fa[name], fb[name]))
                changed = True

        ca, cb = a["classes"], b["classes"]
        for name in sorted(set(cb) - set(ca)):
            res["classes_added"].append((path, name, cb[name]["bases"]))
            changed = True
        for name in sorted(set(ca) - set(cb)):
            res["classes_removed"].append((path, name, ca[name]["bases"]))
            changed = True
        for name in sorted(set(ca) & set(cb)):
            ka, kb = ca[name], cb[name]
            if ka["bases"] != kb["bases"]:
                res["classes_sig_changed"].append((path, name, ka["bases"], kb["bases"]))
                changed = True
            ma, mb = ka["methods"], kb["methods"]
            for m in sorted(set(mb) - set(ma)):
                res["methods_added"].append((path, name, m, mb[m]))
                changed = True
            for m in sorted(set(ma) - set(mb)):
                res["methods_removed"].append((path, name, m, ma[m]))
                changed = True
            for m in sorted(set(ma) & set(mb)):
                if ma[m] != mb[m]:
                    res["methods_sig_changed"].append((path, name, m, ma[m], mb[m]))
                    changed = True
        if changed:
            res["changed_files"].append(path)
    return res


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("repo")
    ap.add_argument("rev_a")
    ap.add_argument("rev_b")
    ap.add_argument("--prefix", default="odoo")
    ap.add_argument("--exclude", action="append", default=[])
    ap.add_argument("--out")
    ap.add_argument("--show-private", action="store_true")
    args = ap.parse_args()

    r = diff_scope(args.repo, args.rev_a, args.rev_b, args.prefix, tuple(args.exclude))

    lines: list[str] = []
    add = lines.append
    add(f"# API diff Python — {args.rev_a} → {args.rev_b} (scope `{args.prefix}/`)\n")
    add(f"Rev A: `{git(args.repo, 'rev-parse', args.rev_a).strip()}`")
    add(f"Rev B: `{git(args.repo, 'rev-parse', args.rev_b).strip()}`\n")
    add(f"Archivos .py (sin tests): {r['files_a']} → {r['files_b']}; "
        f"agregados {len(r['added_files'])}, eliminados {len(r['removed_files'])}, "
        f"con cambios de API {len(r['changed_files'])}\n")

    def sec(title: str, items: list, fmt) -> None:
        if not args.show_private:
            items = [it for it in items if fmt(it)[0]]
        add(f"\n## {title} ({len(items)})\n")
        for it in items:
            add("- " + fmt(it)[1])

    def pub_first(n):
        return (is_public(n),)

    sec("Archivos nuevos", r["added_files"], lambda x: (True, f"`{x}`"))
    sec("Archivos eliminados", r["removed_files"], lambda x: (True, f"`{x}`"))
    sec("Funciones agregadas", r["funcs_added"], lambda x: (is_public(x[1]), f"`{x[1]}{x[2]}` — `{x[0]}`"))
    sec("Funciones eliminadas", r["funcs_removed"], lambda x: (is_public(x[1]), f"`{x[1]}{x[2]}` — `{x[0]}`"))
    sec("Funciones con firma cambiada", r["funcs_sig_changed"],
        lambda x: (is_public(x[1]), f"`{x[1]}`: `{x[2]}` → `{x[3]}` — `{x[0]}`"))
    sec("Clases agregadas", r["classes_added"], lambda x: (is_public(x[1]), f"`{x[1]}` ({x[2]}) — `{x[0]}`"))
    sec("Clases eliminadas", r["classes_removed"], lambda x: (is_public(x[1]), f"`{x[1]}` ({x[2]}) — `{x[0]}`"))
    sec("Clases con base cambiada", r["classes_sig_changed"],
        lambda x: (is_public(x[1]), f"`{x[1]}`: `{x[2]}` → `{x[3]}` — `{x[0]}`"))
    sec("Métodos agregados", r["methods_added"],
        lambda x: (is_public(x[2]), f"`{x[1]}.{x[2]}{x[3]}` — `{x[0]}`"))
    sec("Métodos eliminados", r["methods_removed"],
        lambda x: (is_public(x[2]), f"`{x[1]}.{x[2]}{x[3]}` — `{x[0]}`"))
    sec("Métodos con firma cambiada", r["methods_sig_changed"],
        lambda x: (is_public(x[2]), f"`{x[1]}.{x[2]}`: `{x[3]}` → `{x[4]}` — `{x[0]}`"))

    out = "\n".join(lines) + "\n"
    if args.out:
        Path(args.out).write_text(out)
    else:
        print(out)


if __name__ == "__main__":
    main()

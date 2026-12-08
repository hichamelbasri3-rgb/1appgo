"""Contrôles du socle de collaboration, sans dépendance externe."""
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
DOCS = "AGENTS VISION ARCHITECTURE ROADMAP TASKS CHANGELOG".split()
STATES = {"À CADRER", "PRÊT", "EN COURS", "À AUDITER", "À CORRIGER",
          "BLOQUÉ", "TERMINÉ"}


def check(root):
    for name in DOCS:
        path = root / (name + ".md")
        if not path.is_file() or not path.read_text("utf-8").strip():
            raise ValueError(f"{path.name} absent ou vide")
        for link in re.findall(r"\]\(([^)]+)\)", path.read_text("utf-8")):
            url = urlsplit(link)
            if url.scheme or url.netloc or not url.path:
                continue
            target = (root / unquote(url.path)).resolve()
            if not target.is_relative_to(root.resolve()) or not target.exists():
                raise ValueError(f"{path.name} — lien local invalide : {link}")

    tasks = (root / "TASKS.md").read_text("utf-8")
    graph = {}
    for section in re.split(r"^## ", tasks, flags=re.M)[1:]:
        title, _, body = section.partition("\n")
        key = title.split(" ")[0]
        if not re.fullmatch(r"T-\d{3,}", key) or key in graph:
            raise ValueError(f"ID invalide ou dupliqué : {key}")
        fields = [s.strip() for s in body.strip().partition("\n")[0].split("|")]
        if (len(fields) != 4 or fields[0] not in {"P0", "P1", "P2"}
                or fields[1] not in STATES or fields[2] not in {"Astra", "ChatGPT"}):
            raise ValueError(f"{key} — priorité, état ou rôle invalide")
        for label in ("Périmètre", "- C1", "Relais"):
            if not re.search(rf"^{label} — \S", body, re.M):
                raise ValueError(f"{key} — champ manquant : {label}")
        graph[key] = [] if fields[3] == "-" else fields[3].split(",")
    if not graph:
        raise ValueError("Aucune fiche dans TASKS.md")

    done = set()

    def visit(key, active):
        if key in active:
            raise ValueError(f"Dépendance circulaire : {key}")
        if key not in graph:
            raise ValueError(f"Dépendance inconnue : {key}")
        if key not in done:
            for dep in graph[key]:
                visit(dep.strip(), active | {key})
            done.add(key)

    for key in graph:
        visit(key, set())


if __name__ == "__main__":
    try:
        check(ROOT)
    except ValueError as exc:
        raise SystemExit(str(exc))
    print("Documents, liens et fiches valides.")

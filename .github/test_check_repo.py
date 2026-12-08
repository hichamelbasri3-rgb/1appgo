from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from check_repo import DOCS, check

CARD = """## T-001 — Exemple

P1 | PRÊT | ChatGPT | -

Périmètre — Un fichier.
- C1 — Test reproductible.
Relais — Développer.
"""


class RepositoryTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        for name in DOCS:
            (self.root / (name + ".md")).write_text("# Document\n", "utf-8")
        self.tasks = self.root / "TASKS.md"
        self.tasks.write_text(CARD, "utf-8")

    def invalid(self, source, error):
        self.tasks.write_text(source, "utf-8")
        with self.assertRaisesRegex(ValueError, error):
            check(self.root)

    def test_valid_dependency(self):
        self.tasks.write_text(CARD + CARD.replace("001", "002").replace("| -", "| T-001"), "utf-8")
        check(self.root)

    def test_empty_document(self):
        (self.root / "VISION.md").write_text("", "utf-8")
        self.invalid(CARD, "absent ou vide")

    def test_link(self):
        self.invalid(CARD + "[Lien](absent.md)", "lien local")

    def test_duplicate(self):
        self.invalid(CARD * 2, "dupliqué")

    def test_missing_criterion(self):
        self.invalid(CARD.replace("C1", "C2"), "champ manquant")

    def test_unknown_status(self):
        self.invalid(CARD.replace("PRÊT", "X"), "état")

    def test_missing_dependency(self):
        self.invalid(CARD.replace("| -", "| T-999"), "inconnue")

    def test_cycle(self):
        self.invalid(CARD.replace("| -", "| T-002") +
                     CARD.replace("001", "002").replace("| -", "| T-001"), "circulaire")

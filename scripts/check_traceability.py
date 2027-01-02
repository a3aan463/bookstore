#!/usr/bin/env python3
"""Controleert de traceability tussen documentatie, matrix en feature files.

Regels:
 1. Elke BR in docs/business/business-rules.md heeft in de matrix minstens een positieve en een negatieve test.
 2. Elke US in docs/business/user-stories.md heeft in de matrix minstens een positieve test.
 3. Elke @TC-, @US- en @BR-tag in tests/**/*.feature bestaat in de matrix of documentatie.
 4. Elk scenario in een feature file heeft een @TC-tag.
 5. Elke testcase in de matrix met status Geautomatiseerd of Geslaagd komt in een feature file voor.

Gebruik: python scripts/check_traceability.py [--root .]
Exitcode 0 = in orde, 1 = fouten gevonden.
"""
import argparse
import re
import sys
from pathlib import Path

from openpyxl import load_workbook

SCENARIO_RE = re.compile(r"^\s*(Scenario|Scenario Outline|Scenariosjabloon|Abstract Scenario|Voorbeeld)\b", re.I)
TAG_RE = re.compile(r"@([A-Za-z0-9_\-]+)")


def read_matrix(path: Path):
    wb = load_workbook(path, data_only=True)
    ws = wb["Testcases"]
    rows = []
    for r in ws.iter_rows(min_row=2, values_only=True):
        if not r[0]:
            continue
        tc, us, br, _title, typ, soort, _feat, _prio, fase, status = r[:10]
        brs = [] if (br is None or str(br).strip() in ("", "-")) else [b.strip() for b in str(br).split(",")]
        rows.append(dict(tc=tc, us=us, brs=brs, typ=typ, soort=soort, fase=fase, status=status))
    return rows


def doc_ids(path: Path, prefix: str):
    text = path.read_text(encoding="utf-8")
    return sorted(set(re.findall(rf"^#+ ({prefix}-\d{{3}})\b", text, re.M)))


def scan_features(root: Path):
    """Geeft per scenario (bestand, regelnummer, tags) terug."""
    scenarios = []
    for f in sorted(root.glob("tests/**/*.feature")):
        feature_tags, pending = set(), set()
        seen_feature = False
        for i, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            stripped = line.strip()
            if stripped.startswith("@"):
                pending |= set(TAG_RE.findall(stripped))
            elif re.match(r"^(Feature|Functionaliteit)\b", stripped, re.I) and not seen_feature:
                feature_tags, pending, seen_feature = set(pending), set(), True
            elif SCENARIO_RE.match(line):
                scenarios.append((f, i, feature_tags | pending))
                pending = set()
            elif stripped and not stripped.startswith("#"):
                pending = set()
    return scenarios


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    root = Path(ap.parse_args().root)
    errors = []

    rows = read_matrix(root / "docs/test-strategy/traceability.xlsx")
    tc_ids = {r["tc"] for r in rows}
    brs = doc_ids(root / "docs/business/business-rules.md", "BR")
    uss = doc_ids(root / "docs/business/user-stories.md", "US")

    for br in brs:
        pos = [r for r in rows if br in r["brs"] and r["soort"] == "Positief"]
        neg = [r for r in rows if br in r["brs"] and r["soort"] == "Negatief"]
        if not pos:
            errors.append(f"{br}: geen positieve test in de matrix")
        if not neg:
            errors.append(f"{br}: geen negatieve test in de matrix")
    for us in uss:
        if not [r for r in rows if r["us"] == us and r["soort"] == "Positief"]:
            errors.append(f"{us}: geen positieve test in de matrix")
    for r in rows:
        for b in r["brs"]:
            if b not in brs:
                errors.append(f"{r['tc']}: verwijst naar onbekende {b}")
        if r["us"] not in uss:
            errors.append(f"{r['tc']}: verwijst naar onbekende {r['us']}")

    scenarios = scan_features(root)
    used_tc = set()
    for f, line, tags in scenarios:
        loc = f"{f.relative_to(root)}:{line}"
        tcs = {t for t in tags if t.startswith("TC-")}
        if not tcs:
            errors.append(f"{loc}: scenario zonder @TC-tag")
        for t in tags:
            if t.startswith("TC-") and t not in tc_ids:
                errors.append(f"{loc}: onbekende tag @{t}")
            if t.startswith("US-") and t not in uss:
                errors.append(f"{loc}: onbekende tag @{t}")
            if t.startswith("BR-") and t not in brs:
                errors.append(f"{loc}: onbekende tag @{t}")
        used_tc |= tcs

    for r in rows:
        if r["status"] in ("Geautomatiseerd", "Geslaagd") and r["tc"] not in used_tc:
            errors.append(f"{r['tc']}: status {r['status']} maar geen scenario met @{r['tc']}")

    print(f"Matrix: {len(rows)} testcases | business rules: {len(brs)} | user stories: {len(uss)} | scenario's in feature files: {len(scenarios)}")
    if errors:
        print(f"\n{len(errors)} probleem(en):")
        for e in errors:
            print(f" - {e}")
        return 1
    print("Traceability in orde.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

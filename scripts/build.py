"""Build the periodic table of elements from PubChem's periodic table CSV.

archive/pubchem-periodic-table.csv  https://pubchem.ncbi.nlm.nih.gov/rest/pug/periodictable/CSV
-> data/elements.csv  one row per element, with period and group added

Run: python3 scripts/build.py
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RENAME = {
    "AtomicNumber": "atomic_number", "Symbol": "symbol", "Name": "name", "AtomicWeight": "atomic_weight",
    "ElectronConfiguration": "electron_configuration", "Electronegativity": "electronegativity_pauling",
    "AtomicRadius": "atomic_radius_pm", "IonizationEnergy": "ionization_energy_ev", "ElectronAffinity": "electron_affinity_ev",
    "OxidationStates": "oxidation_states", "StandardState": "standard_state", "MeltingPoint": "melting_point_k",
    "BoilingPoint": "boiling_point_k", "Density": "density_g_cm3", "GroupBlock": "group_block", "CPKHexColor": "cpk_hex_color",
}
PERIOD_END = [2, 10, 18, 36, 54, 86, 118]


def period(z):
    return next(i + 1 for i, end in enumerate(PERIOD_END) if z <= end)


def group(z):
    """IUPAC group 1-18; blank for lanthanides (57-71) and actinides (89-103) except La and Ac in group 3."""
    if z in (1,):
        return 1
    if z == 2:
        return 18
    p = period(z)
    start = [0, 1, 3, 11, 19, 37, 55, 87][p]
    pos = z - start  # 0-based position in the period
    if p in (2, 3):
        return pos + 1 if pos < 2 else pos + 11
    if p in (4, 5):
        return pos + 1
    # periods 6 and 7 have the 14 f-block elements after group 3
    if pos < 3:
        return pos + 1
    if pos < 17:
        return ""
    return pos - 13


def main():
    with open(ROOT / "archive" / "pubchem-periodic-table.csv", newline="", encoding="utf-8") as f:
        raw = list(csv.DictReader(f))
    assert len(raw) == 118 and set(RENAME) | {"YearDiscovered"} == set(raw[0]), raw[0].keys()
    head = ["atomic_number", "symbol", "name", "period", "group", "group_block", "standard_state", "atomic_weight",
            "electron_configuration", "electronegativity_pauling", "atomic_radius_pm", "ionization_energy_ev",
            "electron_affinity_ev", "oxidation_states", "melting_point_k", "boiling_point_k", "density_g_cm3",
            "year_discovered", "known_since_antiquity", "cpk_hex_color"]
    rows = []
    for r in raw:
        d = {RENAME[k]: v.strip() for k, v in r.items() if k in RENAME}
        z = int(d["atomic_number"])
        y = r["YearDiscovered"].strip()
        d.update(period=period(z), group=group(z), year_discovered=y if y.isdigit() else "", known_since_antiquity=(y == "Ancient"))
        assert y.isdigit() or y == "Ancient", (z, y)
        rows.append([d[h] for h in head])
    with open(ROOT / "data" / "elements.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(head)
        w.writerows(rows)
    groups = {r[1]: r[4] for r in rows}
    assert groups["Fe"] == 8 and groups["Au"] == 11 and groups["Og"] == 18 and groups["La"] == 3 and groups["Ce"] == "" and groups["Lu"] == "" and groups["Hf"] == 4, groups
    print(f"{len(rows)} elements")


if __name__ == "__main__":
    main()

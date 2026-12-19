All 118 chemical elements in one table, from hydrogen to oganesson, with the properties people look up most: atomic weight, electron configuration, electronegativity, atomic radius, ionization energy, melting and boiling points, density, state, family and the year each was discovered. PubChem counts thirteen elements, including gold, iron, copper and carbon, as known since antiquity; the 1800s found more than any other century, 47; the newest, the synthetic superheavy elements up to oganesson (atomic number 118), were made between the 1990s and 2010. The data comes from PubChem, the US National Library of Medicine's chemistry database.

## What stands out

- **Most elements were found between 1750 and 1950**: 79 of the 105 with a discovery date. The 1800s alone found 47, as electrolysis and spectroscopy revealed new metals and gases.
- **The 1900s found 31**, including most of the radioactive and synthetic elements; five more are dated 2000 or later.
- **Osmium is the densest element** (22.6 grams per cubic centimetre); helium has the lowest melting point (under 1 kelvin, and only under pressure), and carbon the highest (it turns straight to gas at normal pressure and melts only under pressure).

## Data

`data/elements.csv`: one row per element (118 rows), with atomic number, symbol, name, period and group, family, state at room temperature, atomic weight, electron configuration, electronegativity (Pauling scale), atomic radius (picometres), first ionization energy and electron affinity (electronvolts), oxidation states, melting and boiling points (kelvin), density (grams per cubic centimetre), year of discovery, whether it has been known since antiquity, and its conventional display colour.

Period and group are added from the atomic number using the standard IUPAC layout, with lanthanum and actinium in group 3 and the other lanthanides and actinides without a group. Values are as PubChem gives them, compiled from cited sources such as the CRC Handbook and NIST (see each element's page on PubChem). Atomic weights are PubChem's, at mixed precision, and some differ from IUPAC's standard values (lithium 7.0 against 6.94). Atomic radius is the van der Waals radius. PubChem's discovery data has quirks we keep as published: it lists aluminium as known since antiquity (it was first isolated in 1825) and dates fluorine to 1670 (usually credited to 1810 or 1886). Many properties are not known for the short-lived synthetic elements and are blank. Discovery years for the oldest elements are the dates usually credited (for example 1669 for phosphorus).

## Source and licence

[PubChem Periodic Table](https://pubchem.ncbi.nlm.nih.gov/periodic-table/), National Center for Biotechnology Information, US National Library of Medicine ([CSV](https://pubchem.ncbi.nlm.nih.gov/rest/pug/periodictable/CSV)). NCBI places no restrictions on the use or distribution of the data it holds ([NCBI policies](https://www.ncbi.nlm.nih.gov/home/about/policies/)). Please credit PubChem.

## Upkeep

Frozen snapshot, retrieved on 19 December 2026. The source file is in `archive/` with its checksum in `datapackage.json`; `python3 scripts/build.py` rebuilds the CSV from it.

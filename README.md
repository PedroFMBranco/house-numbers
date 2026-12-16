# Count from 1

Every dot is an address. Five cities light up from their lowest house number to their highest, and you can see how each one counts.

**[Open the map](https://pedrofmbranco.github.io/house-numbers/)**

[![Venice with every address coloured by its house number](docs/preview.png)](https://pedrofmbranco.github.io/house-numbers/)

| City | What you see |
|---|---|
| [Venice](https://pedrofmbranco.github.io/house-numbers/?city=venice) | Houses are numbered by district, not by street. Castello runs past 7,000. |
| [Amsterdam](https://pedrofmbranco.github.io/house-numbers/?city=amsterdam) | The ring canals all start at their northern end. |
| [San Francisco](https://pedrofmbranco.github.io/house-numbers/?city=san-francisco) | Most streets count up from Market Street. |
| [Paris](https://pedrofmbranco.github.io/house-numbers/?city=paris) | Streets leading away from the Seine start counting at the river. |
| [Buenos Aires](https://pedrofmbranco.github.io/house-numbers/?city=buenos-aires) | Every block is worth 100. |

Zoom in and point at a dot (or tap it) to read its number. Colour shows where the number ranks within its city, so you can't compare colours between cities.

## Add your city

You need Python 3 and QGIS with the [OpenAddresses Downloader](https://github.com/ColdLabs/qgis-openaddresses) plugin. There are no other dependencies.

1. Get the box to download, 4 km wide, around a point:

   ```bash
   python3 scripts/pack.py extent -9.140 38.716
   ```

2. Run the plugin on that extent and save the addresses as a GeoPackage. Save the source licences too, and read them before you publish anything.
3. Pack the addresses. The arguments are the id, the same centre, the width in km, and the file:

   ```bash
   python3 scripts/pack.py pack lisbon -9.140 38.716 4 addresses.gpkg
   ```

4. Add the id to `CITIES` in `scripts/build.py`, and its name, caption and credit to `N` in `src/page.html`.
5. Build `docs/index.html`, which is a single file that works on its own:

   ```bash
   python3 scripts/build.py
   ```

## What the data is, and isn't

- Downloaded from [OpenAddresses](https://openaddresses.io/) in December 2026. It's a snapshot and doesn't update.
- One dot per location, not per address. Flats that share a point count once, with the lowest number at that point.
- Only the leading digits of a number are used, so 12, 12A and 12-14 are all 12. Addresses without a number aren't drawn.
- The boxes cover city centres (4 km wide, Venice 5.2 km), not whole cities.

## Licences

The code is [MIT](LICENSE). The address data in `data/` and `docs/index.html` keeps its own licences. It was changed as described above.

| City | Source | Licence |
|---|---|---|
| Venice | Istat and Agenzia delle Entrate | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| Amsterdam | BAG, the Netherlands | [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) |
| San Francisco | City and County of San Francisco | [PDDL](https://opendatacommons.org/licenses/pddl/1-0/) |
| Paris | Base Adresse Nationale | [Licence Ouverte 2.0](https://www.etalab.gouv.fr/licence-ouverte-open-licence/) |
| Buenos Aires | Buenos Aires Ciudad | [CC BY 2.5 AR](https://creativecommons.org/licenses/by/2.5/ar/) |

## Earlier work

House numbers have been mapped in colour before, for example [in Amsterdam](https://github.com/huytrinh03/Amsterdam-house-number).

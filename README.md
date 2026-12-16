# Count from 1

Every dot is an address. Thirteen cities light up from their lowest house number to their highest, and you can see how each one counts.

**[Open the map](https://house-numbers.coldlabs.app/)**

[![Venice with every address coloured by its house number](docs/preview.png)](https://house-numbers.coldlabs.app/)

| City | What you see |
|---|---|
| [Amsterdam](https://house-numbers.coldlabs.app/?city=amsterdam) | The ring canals all start at their northern end. |
| [Barcelona](https://house-numbers.coldlabs.app/?city=barcelona) | Most streets that run inland count up from the sea. |
| [Berlin](https://house-numbers.coldlabs.app/?city=berlin) | Many streets count up one side and come back down the other. |
| [Buenos Aires](https://house-numbers.coldlabs.app/?city=buenos-aires) | Every block is worth 100. |
| [Lisbon](https://house-numbers.coldlabs.app/?city=lisbon) | Most streets leading away from the Tagus count up from it. |
| [New Orleans](https://house-numbers.coldlabs.app/?city=new-orleans) | Most streets count up from Canal Street or from the Mississippi. |
| [Paris](https://house-numbers.coldlabs.app/?city=paris) | Streets leading away from the Seine start counting at the river. |
| [Porto](https://house-numbers.coldlabs.app/?city=porto) | House numbers are metres: on most straight streets, No. 200 is about 200 m along. |
| [Prague](https://house-numbers.coldlabs.app/?city=prague) | Houses have two numbers. This is the first one, which belongs to the district, not the street. |
| [Salt Lake City](https://house-numbers.coldlabs.app/?city=salt-lake-city) | The whole grid counts outward from Temple Square. |
| [San Francisco](https://house-numbers.coldlabs.app/?city=san-francisco) | Most streets count up from Market Street, so the numbers spread out in a wave. |
| [Tokyo](https://house-numbers.coldlabs.app/?city=tokyo) | Blocks have numbers, streets do not. This is the block number, which starts again in each neighbourhood. |
| [Venice](https://house-numbers.coldlabs.app/?city=venice) | Houses are numbered by district, not by street. Castello runs past 7,000. |

Zoom in and point at a dot (or tap it) to read its number. Colour shows where the number ranks within its city, so you can't compare colours between cities.

## Add your city

You need Python 3 and QGIS with the [OpenAddresses Downloader](https://github.com/ColdLabs/qgis-openaddresses) plugin. There are no other dependencies.

1. Get the box to download, 4 km wide, around a point:

   ```bash
   python3 scripts/pack.py extent 10.746 59.913
   ```

2. Run the plugin on that extent and save the addresses as a GeoPackage. Save the source licences too, and read them before you publish anything.
3. Pack the addresses into `docs/data/`. The arguments are the id, the same centre, the width in km, and the file:

   ```bash
   python3 scripts/pack.py pack oslo 10.746 59.913 4 addresses.gpkg
   ```

4. Add the id, name, caption and credit to `N` in `docs/index.html`.
5. Look at it:

   ```bash
   python3 -m http.server -d docs
   ```

## How the captions were checked

Each caption was tested on the downloaded addresses, then compared with a description of the city's rule. "Straight" means the two ends are at least 80% as far apart as the street is long. Where a rule holds for most streets but not all, the caption says so.

| City | In the addresses | The rule, described elsewhere |
|---|---|---|
| Amsterdam | No. 1 on Singel, Herengracht, Keizersgracht and Prinsengracht is at the northern end. | The canals [count from the Brouwersgracht](https://en.wikipedia.org/wiki/Brouwersgracht). |
| Barcelona | 201 of 260 streets running inland count up from the sea. | In much of the Eixample, [low numbers are on the sea side](https://www.elnacional.cat/ca/estil-vida/aquest-detall-carrers-barcelona-permet-saber-cap-on-es-mar-sense-utilitzar-google-maps_1733741_102.html). |
| Berlin | 113 of 155 streets end beside their own start, with neighbours numbered in order. | The older ["horseshoe" numbering](https://www.tagesspiegel.de/berlin/wie-das-chaos-bei-den-berliner-hausnummern-entstand-3713269.html). |
| Buenos Aires | 100 numbers take up 100 m (median of 93 streets). | Numbers go up [by 100 with each block](https://revistasuma.fespm.es/sites/revistasuma.fespm.es/IMG/pdf/50/093-096.pdf). |
| Lisbon | 321 of 379 streets leading away from the Tagus count up from it. | Lisbon counts ["from the river"](https://en.wikipedia.org/wiki/House_numbering#Portugal). |
| New Orleans | 79 of 95 streets leading away from Canal Street, and 78 of 86 leading away from the river, count up from it. | The 1890s system is [based on Canal Street and the river](https://prcno.org/house-got-number/). |
| Paris | 401 of 428 streets leading away from the Seine count up from it. | Streets perpendicular to the Seine [start at the Seine](https://www.paris.fr/pages/les-voies-de-paris-denominations-et-numeros-d-immeubles-7550). |
| Porto | One number is 1.01 m (median of 162 straight streets), and 112 of them are within 20% of 1 m. In Lisbon the median is 3.1 m. | Streets are [measured "metro a metro"](https://www.mobtporto.pt/storage/app/media/Documentos%20Gerais/CRMP_vers%C3%A3o_atualizada_20220802.pdf) (city code, article B-2/11). |
| Prague | Addresses are written with two numbers, such as 1360/9. The first doesn't follow the street. | The [red plate number](https://livingprague.com/prague-districts/red-and-blue-plates/) is unique within its district. |
| Salt Lake City | The number and the distance from Temple Square correlate at 0.999. | The grid starts at [Main Street and South Temple](https://prod.saltlakecounty.gov/addressing/standards--ordinances/), the corner of Temple Square. |
| San Francisco | 127 of 146 longer streets count up from Market Street. | Market Street is [the starting point](https://codelibrary.amlegal.com/codes/san_francisco/latest/sf_building/0-0-0-94449) for streets that begin there. |
| Tokyo | Addresses have a neighbourhood and a block number, and no street. | Japan numbers [blocks, then buildings](https://en.wikipedia.org/wiki/Japanese_addressing_system). |
| Venice | The street field holds the district, and each district has its own run of numbers. | Each district is [numbered from one end to the other](https://historywalksvenice.com/article/modern-venice/venetian-house-numbers/). |

## What the data is, and isn't

- Downloaded from [OpenAddresses](https://openaddresses.io/) in December 2026. It's a snapshot and doesn't update.
- One dot per location, not per address. Flats that share a point count once, with the lowest number at that point.
- Only the leading digits of a number are used, so 12, 12A and 12-14 are all 12. Addresses without a number aren't drawn.
- A few numbers are typing errors or placeholders in the source, such as 256715 in Porto or 9998 in Barcelona. The script drops numbers that sit far above the rest.
- The boxes cover city centres (4 to 5.2 km wide), not whole cities.

## Visits

The live page counts visits with Cloudflare Web Analytics, which uses no cookies.

## Licences

The code is [MIT](LICENSE). The address data in `docs/data/` keeps its own licences. It was changed as described above.

| City | Source | Licence |
|---|---|---|
| Amsterdam | BAG, the Netherlands | [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) |
| Barcelona | scne.es | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| Berlin | Berlin open data | [DL-DE Zero 2.0](https://www.govdata.de/dl-de/zero-2-0) |
| Buenos Aires | Buenos Aires Ciudad | [CC BY 2.5 AR](https://creativecommons.org/licenses/by/2.5/ar/) |
| Lisbon, Porto | Instituto Nacional de Estatística, I.P. | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| New Orleans | City of New Orleans | [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) |
| Paris | Base Adresse Nationale | [Licence Ouverte 2.0](https://www.etalab.gouv.fr/licence-ouverte-open-licence/) |
| Prague | ČÚZK | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| Salt Lake City | Utah UGRC | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| San Francisco | City and County of San Francisco | [PDDL](https://opendatacommons.org/licenses/pddl/1-0/) |
| Tokyo | Digital Agency, Address Base Registry; Ministry of Land, Infrastructure, Transport and Tourism | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| Venice | Istat and Agenzia delle Entrate | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |

## Earlier work

House numbers have been mapped in colour before, for example [in Amsterdam](https://github.com/huytrinh03/Amsterdam-house-number).

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

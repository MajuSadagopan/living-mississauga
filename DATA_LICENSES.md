# Data licenses and attribution

This project is for the Kitchener-Waterloo area: Kitchener, Waterloo, and Cambridge. The city folder is
`cities/kitchener-waterloo/`. The baked-city and live-feed sections below still describe the Boston example. Those Boston terms
are not Kitchener-Waterloo's.

The MIT license covers the code in this repository. It does not cover data. Every source keeps its own terms.

## Kitchener-Waterloo, checked so far

These terms were read for the feeds this city uses. The registry is `cities/kitchener-waterloo/registry/sources.json`.

- OpenStreetMap and Overture: the worldwide bake's tiles include both, so the tile package is offered under the
  [Open Database License 1.0](https://opendatacommons.org/licenses/odbl/1-0/). Keep © OpenStreetMap contributors and
  Overture Maps Foundation attribution with it.
- Grand River Transit and ION: using the data means accepting the Region of Waterloo Open Data Licence
  ([open data page](https://www.regionofwaterloo.ca/government-and-council/transparency-and-accountability/open-data/)).
  Use, including commercial use, is allowed. Do not present the data as endorsed by the Region. The page heading says
  version 2.0, and a later paragraph says version 1.0. Credit is optional: "Contains information provided by the Regional
  Municipality of Waterloo under licence."
- GO Transit static GTFS: [Access and Use Agreement](https://www.gotransit.com/en/partner-with-us/software-developers).
  Required legend: "Data used in this product or service is provided with the permission of Metrolinx." Metrolinx
  trademarks are not licensed. Live GO vehicles need a free Metrolinx access key.
- Open-Meteo: CC BY 4.0; the free tier is non-commercial. This city uses it for cloud, precipitation, visibility and snow depth when the city page does not publish them.
- adsb.fi aircraft: personal, non-commercial use, with citation and link. `AIRCRAFT_PROVIDER=adsb.lol` switches to ODbL data.
- Environment Canada city-page weather: the Open Government Licence – Canada was opened at
  [https://open.canada.ca/en/open-government-licence-canada](https://open.canada.ca/en/open-government-licence-canada).
  Environment Canada's Data Services End-use Licence, version 2.1.1 (August 2026), was read at
  `https://raw.githubusercontent.com/ECCC-MSC/open-data/master/docs/licence/readme_en.md`. Attribution:
  "Data Source: Environment and Climate Change Canada". The older page
  `https://eccc-msc.github.io/open-data/licence/readme_en/` still returned HTTP 404.

The Neuron GBFS feed linked from the GRT open-data page did not return usable data when checked, so its terms are not
listed here.

## Boston example

The Boston example's full record for each source is in `cities/boston/registry/*.json` and summarized in
[cities/boston/DATA_SOURCES.md](cities/boston/DATA_SOURCES.md).

## The baked city

These downloadable tiles are the Boston example. They combine several datasets. Because they include OpenStreetMap and Overture data, **the tile package is
offered under the [Open Database License 1.0](https://opendatacommons.org/licenses/odbl/1-0/)**. Keep this attribution with it:

- © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright) (ODbL): streets, rail, land use, inland water, places
- [Overture Maps Foundation](https://overturemaps.org/) (ODbL): building footprints outside Boston, coastline
- City of Boston Planning Department (PDDL): 3D building and bridge models, neighborhood boundaries, street lights
- City of Cambridge GIS: building heights
- USGS 3D Elevation Program (public domain): terrain, building heights and tree positions from LiDAR
- Terrain Tiles (Mapzen, AWS Open Data): terrain in the outer suburbs
- MBTA and MassDOT: route shapes, used under the MassDOT developers license

Overlays (the "Under the city" layers) are a separate layer beside the tiles, made from:

- MassGIS and the Office of Coastal Zone Management: historic high water lines
- City of Boston, Climate Ready Boston (PDDL): sea level rise flood extents
- HIFLD (U.S. Department of Homeland Security): transmission lines. NOAA, via Massachusetts EEA: transmission substations
- Boston Groundwater Trust: lots on wood pilings. No reuse terms are stated; shown with credit
- © OpenStreetMap contributors (ODbL): road tunnels

The city to come is a separate layer beside the tiles, made from:

- City of Boston Planning Department: 3D models of development projects. No licence is stated on the layer; its sibling, the model of existing
  buildings, is PDDL. Shown with credit

What Wikipedia says about a building is fetched when its card is opened, and shown with its source:

- Wikidata (CC0): which buildings have an article or a picture
- Wikipedia (CC BY-SA 4.0): the opening words of the article, with a link to it
- Wikimedia Commons: the picture, under its own licence, with its maker's name and a link to its page

Tours are a list beside the tiles; their narration and pictures are relayed from their maker, not copied:

- National Park Service: tours, stop text, narration and pictures. Generally in the public domain

Maps of the past are not copied: the page shows tiles relayed from their makers, with credit beside the chooser:

- Leventhal Map & Education Center at the Boston Public Library: georeferenced urban atlases (Atlascope), 1798 to 1938
- MassGIS: aerial imagery, 1990s to 2025

Building records are a separate layer beside the tiles, made from:

- City of Boston Assessing (PDDL): property assessment and parcels. The owner's mailing address and the owner-occupancy flag are not used
- City of Boston Environment Department (PDDL): building energy reporting (BERDO)
- Boston Landmarks Commission (PDDL): landmarks
- Boston Planning Department (PDDL): Article 80 development projects
- Massachusetts Historical Commission, distributed by MassGIS: Inventory of Historic and Archaeological Assets (MACRIS). No reuse terms are stated; it is shown with credit and a link to each record

## Live feeds with conditions

| Source | Condition |
|---|---|
| adsb.fi (aircraft) | Personal, non-commercial use, with citation and link. `AIRCRAFT_PROVIDER=adsb.lol` switches to ODbL data. |
| Open-Meteo (weather model) | CC BY 4.0, free tier is non-commercial |
| MBTA | MassDOT developers license; no use of MBTA marks or implied endorsement |
| Open Waters AIS (ships) | Free for personal use; commercial use by arrangement. Credit Open Waters AIS (openwaters.io/ais) and, for partner data, AISHub (aishub.net). Volunteer-receiver data is CC0 and the aggregate ODbL. Not for navigation. |
| iNaturalist | Observations carry their observers' licenses; only facts and links are shown |
| Venue coordinates | Partly from OpenStreetMap (ODbL) |

## Feeds whose terms are not stated or are unclear

Included because they are openly published and this is a small non-commercial experiment. Any can be switched off with
`DISABLE_ADAPTERS`, and we will remove one on request from its publisher.

- **IODA** (Georgia Tech): no data license found
- **WHOI Robots4Whales**, **MWRA CSO and reservoir pages**: public pages with no stated data terms
- **Passio GO** shuttle feeds: listed publicly on Transitland, no terms found
- **TransitMatters** slow zones, **atis.info** (Logan ATIS), **Bluebikes** GBFS: public feeds, data terms not stated or not read
- **data.boston.gov**: robots.txt asks crawlers to skip `/api/`; the documented open-data API is polled every 3 to 12 hours

## Not used

Sources whose terms or access controls rule this use out are recorded as `restricted` in the registry and are not contacted. Adapters for
Amtrak, MLB and NHL exist but stay off until an operator confirms permission.

This project is an independent experiment, not affiliated with or endorsed by the Regional Municipality of Waterloo,
Grand River Transit, Metrolinx, GO Transit, the MBTA, the City of Boston or any data provider.
Names and marks belong to their owners. Living Boston remains the upstream project this fork is built on.

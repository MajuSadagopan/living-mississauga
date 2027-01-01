# Living Kitchener-Waterloo

**This project is for the Kitchener-Waterloo area: Kitchener, Waterloo, and Cambridge.**

The city folder is `cities/kitchener-waterloo/`. It covers Kitchener, Waterloo, and Cambridge. With `CITY` unset, the engine still runs the Boston example in `cities/boston/`.

This repository is a fork of [Living Boston](https://github.com/RealMithrandir/living-boston), by [Philip Anderson](https://pja.fyi), part of [Living World](https://world.pja.fyi).

**Build a city:** [Start a city](docs/NEW_CITY.md). One command makes its folder and another builds its map from worldwide open data.

![Downtown Boston, the harbor and Logan at golden hour](docs/media/skyline.jpg)

The pictures on this page are of the upstream Boston scene.

It began as a question: what would a city look like if its open data were not a dashboard but a place? This project asks that of Kitchener, Waterloo, and Cambridge. It is an independent experiment built with AI-assisted development.

| | |
|---|---|
| ![Back Bay after dark](docs/media/night.jpg) | ![A JetBlue A320 near Logan](docs/media/logan.jpg) |
| ![Trains in the tunnels under downtown](docs/media/underground.jpg) | ![Snow preview over Beacon Hill](docs/media/snow.jpg) |
| ![An 1890 atlas of Back Bay under today's buildings](docs/media/past.jpg) | ![Trinity Church with its public record](docs/media/record.jpg) |
| ![Back Bay in 1880, on the atlas of 1874](docs/media/year.jpg) | ![The Freedom Trail at Boston Common, with the rangers' narration](docs/media/tour.jpg) |

## What this Kitchener-Waterloo city shows

These are the pieces baked and wired for `cities/kitchener-waterloo/`. Tiles are not stored in git; bake them before the first run.

- **A first map from worldwide data.** Streets, buildings, trees, lamps, terrain, and the Grand River as inland water, from OpenStreetMap, Overture, and Terrarium elevation. Building heights missing from OpenStreetMap and Overture are estimated, so some towers come out short. There is no harbour; Grand River water is inland water from that bake.
- **Worldwide live feeds.** Aircraft, ships in the city bounds (there is no harbour, so expect little), sky, earthquakes, and iNaturalist. eBird stays dormant without `EBIRD_API_KEY`.
- **Weather.** The current observation is Environment Canada's Kitchener city page, observed at Region of Waterloo International Airport. Cloud, precipitation, visibility and snow depth come from Open-Meteo when that request succeeds. Weather alerts are not drawn: the alerts API returned no features when checked.
- **Grand River Transit and ION.** Keyless GTFS-realtime vehicle positions and static GTFS, with no adapter code:
  - Bus positions: `https://webapps.regionofwaterloo.ca/api/grt-routes/api/vehiclepositions/1` with static zip `https://webapps.regionofwaterloo.ca/api/grt-routes/api/staticfeeds/1`
  - ION positions: `https://webapps.regionofwaterloo.ca/api/grt-routes/api/vehiclepositions/2` with static zip `https://webapps.regionofwaterloo.ca/api/grt-routes/api/staticfeeds/2`
  - Do not use the vehicle-positions URL with no `/1` or `/2`; that unsuffixed feed was stale when checked.
- **GO Transit lines.** The static zip `https://assets.metrolinx.com/raw/upload/Documents/Metrolinx/Open%20Data/GO-GTFS.zip` includes the Kitchener rail line and GO bus corridors. Live GO vehicles need a Metrolinx access key and a city adapter; the engine's `city.json` transit entry cannot carry that key. An unauthenticated vehicle call returned HTTP 401.
- **Place settings for this region.** Centre 43.4255, −80.4425. First bounds south 43.32, west −80.64, north 43.54, east −80.24. `"units": "metric"`, `"tz": "America/Toronto"`. Airport CYKF, Region of Waterloo International Airport, with `geoidM` −35.9. `new-city` will write Pearson unless the airport block is replaced by hand.

Safe to leave undone for a first city: building records, the year slider, historic maps, tours, Neuron shared bikes until that feed responds, live GO vehicles until a Metrolinx key exists, and a custom building or LiDAR bake. Canadian radar was not verified; the radar layer can stay empty. The US National Weather Service station Boston uses does not cover this region.

Using Grand River Transit data means accepting the Region of Waterloo Open Data Licence. GO GTFS is under the Metrolinx Access and Use Agreement, with the legend “Data used in this product or service is provided with the permission of Metrolinx.” OpenStreetMap attribution has to stay visible. Environment Canada terms were read at `https://raw.githubusercontent.com/ECCC-MSC/open-data/master/docs/licence/readme_en.md` (Data Services End-use Licence 2.1.1). Credit: “Data Source: Environment and Climate Change Canada”.

## What the Boston example still does

`cities/boston/` is the full upstream example: Boston's 3D model, LiDAR, MBTA vehicles, tide, building records, tours, and the other Boston layers. Those counts and feeds belong to Boston. They are not a description of Kitchener, Waterloo, or Cambridge. Seattle (`cities/seattle/`) is the small example of a city built from worldwide data.

## Run it

Needs Node 22.12 or newer. Node 20.19 and later 20 releases also work.

```sh
git clone https://github.com/MajuSadagopan/living-mississauga && cd living-mississauga
npm install
sh tools/get-city.sh     # Boston example tiles, about 200 MB, checksum verified
npm run build
npm start                # http://localhost:8787
```

No keys are needed. `npm run dev` gives hot reload on port 5173.

With `CITY` unset, those commands run the Boston example. `tools/get-city.sh` fetches Boston's tiles. For this city:

```sh
echo "CITY=kitchener-waterloo" >> .env
npm run bake
npm run dev          # http://localhost:5173
```

The worldwide bake needs [uv](https://docs.astral.sh/uv/). See [docs/NEW_CITY.md](docs/NEW_CITY.md). Geofabrik's Ontario extract failed TLS on the machine that first baked this city, so `bake.json` uses the Ontario extract at `https://download.openstreetmap.fr/extracts/north-america/canada/ontario-latest.osm.pbf`.

**Deploy it** on a small server with Docker and Cloudflare: [docs/DEPLOY.md](docs/DEPLOY.md). The figures there were measured on the Boston example.

## How it works

```
 public sources ──► adapters ──► store ──► one shared stream ──► browser
                       │           ├──► rules ──► observations
                       │           └──► SQLite history
 OSM · 3D model · LiDAR ──► bake ──► compressed tiles ──► browser
```

Three.js with hand-written shaders, one Node process, SQLite, server-sent events. No map library, no UI framework, no external services. Each source is one small file; adding one needs no core changes. Everything about the Boston example is in `cities/boston/`. Details: [ARCHITECTURE.md](ARCHITECTURE.md), [writing an adapter](docs/ADAPTERS.md).

## Data

The Kitchener-Waterloo registry is in `cities/kitchener-waterloo/registry/`. The generated list is [cities/kitchener-waterloo/DATA_SOURCES.md](cities/kitchener-waterloo/DATA_SOURCES.md). The Boston example's investigated sources are in [cities/boston/DATA_SOURCES.md](cities/boston/DATA_SOURCES.md). Licenses and attribution are in [DATA_LICENSES.md](DATA_LICENSES.md).

The default aircraft feed is for personal, non-commercial use. A public deployment needs permission or `AIRCRAFT_PROVIDER=adsb.lol`.

Privacy by design: nothing about a named person, and no military, police, medical or privacy-flagged aircraft.

## Other cities

People are building this for other places. They are on a globe at [Living World](https://world.pja.fyi). Add yours to
[the list](https://github.com/RealMithrandir/living-world#add-a-city), or ask for one. Questions and progress go in
[Discussions](https://github.com/RealMithrandir/living-boston/discussions).

A city is one folder, `cities/<id>/`, and the engine around it names no place. To start yours, fork this repository, clone your
fork, and give the city a name and the coordinates of its centre:

```sh
npm install
npm run new-city -- lisbon "Lisbon" 38.72 -9.14
CITY=lisbon npm run bake      # buildings, terrain, water and streets from worldwide open data
CITY=lisbon npm run dev       # http://localhost:5173
```

The bake needs [uv](https://docs.astral.sh/uv/) and a few minutes. All of it runs on Linux and macOS, and on Windows inside WSL.

That gives your streets with live aircraft, ships, weather, satellites, earthquakes and wildlife on the first day, with no code.
Transit that publishes GTFS-realtime is one entry in a file. The rest is local feeds, one small file each:
**[docs/NEW_CITY.md](docs/NEW_CITY.md)**. `cities/boston/` is the full example and `cities/seattle/` the small one.

A fork that only adds its own folder pulls engine updates without conflicts. Fixes and features every city can use are welcome
back here as pull requests: [CONTRIBUTING.md](CONTRIBUTING.md). The worldwide bake was adapted from the one in
[living-kerry](https://github.com/seanhorgan/living-kerry) and [living-dublin](https://github.com/seanhorgan/living-dublin).

Each city keeps its own data terms: carry the OpenStreetMap attribution with the tiles and read the terms of your local feeds. The
default aircraft feed is for personal, non-commercial use.

### If you fork it

Two things I ask:

- **Keep the credit.** About shows "Built on Living Boston" and "Part of Living World" for every city. It is one line, and it is
  how people find the other places.
- **Add your place to Living World.** Send a pull request or open an issue on
  [its list](https://github.com/RealMithrandir/living-world#add-a-city), and it joins the globe at
  [world.pja.fyi](https://world.pja.fyi). You can show your own name and link there.

Write your own words too. Your city's title, description and link preview come from `cities/<id>/city.json`, with your name (`by`)
and an email signup if you want one (`newsletter`). This README is for the Kitchener-Waterloo area. Boston's counts belong to the Boston example and will not be right for another place.

## Using it

Drag to pan, right-drag to turn and tilt, scroll to zoom. On touch, pinch and twist. Click anything; double-click a vehicle to ride along.
`/` search · `L` layers · `P` places · `T` time and playback · `U` underground · `M` ambient · `H` hide interface · `?` about

Click a building for its record, and a vehicle to follow it or ride along. Tours, the year slider, and the other Boston layers appear only when that city has baked them.

## Known limits

- Until `CITY` names `kitchener-waterloo`, the app is the Boston example.
- An alpha. Tuned on a desktop GPU and tried in Chrome on Linux and Windows and on a phone. Safari, Firefox and integrated graphics
  get lighter settings but little real testing. Settings shows which GPU and quality tier are in use. On a laptop with two GPUs, make sure the browser uses the fast one.
- Street cars, lit windows and some lamps are simulated.
- The worldwide bake estimates building heights that OpenStreetMap and Overture do not record.
- This city does not draw weather alerts, tide predictions, river gauges, live GO vehicles, building records, a year slider, historic maps, or tours.
- Ships are heard by volunteer receivers on shore. This region has no harbour.
- This city uses `"units": "metric"`. The engine default is US units.

More on the engine in [ROADMAP.md](ROADMAP.md).

## Development

[CONTRIBUTING.md](CONTRIBUTING.md) says what to send and how. `npm test` · `npm run typecheck` · `npm run probe -- '^transit-' 20` runs adapters against the real feeds · `npm run registry` rewrites the source report from a running server · `tools/dev/` has screenshot, load, soak and film tools (Chromium via `npx playwright install chromium`).

Code is [MIT](LICENSE). Data keeps its own licenses. Not affiliated with or endorsed by the Regional Municipality of Waterloo, Grand River Transit, Metrolinx, GO Transit, the MBTA, the City of Boston or any data provider.
Not for navigation or safety decisions.

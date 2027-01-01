# Data sources

Generated 2027-01-01 20:07 UTC by `npm run registry` from the registry files and a running server. Do not edit by hand; edit the registry.

**14 sources investigated.** 10 integrated with no credentials, 3 integrated but waiting for a key, 1 baked into the city, 0 verified but not integrated, 0 restricted by terms or access, 0 unavailable, 0 rejected. At generation time 9 adapters were healthy and 1 were failing.

Classes: *live*, *near-real-time*, *scheduled*, *historical*, *static*, *simulated*. "Age" is how old the newest observation was when we last heard from the source. Full fields (endpoints, limits, licenses, caveats) are in the registry files and in the app under data sources.

## Waiting for a key

| Source | What it adds | To activate |
|---|---|---|
| Birds | JSON | EBIRD_API_KEY |
| AIS Stream | AIS position and static messages over websocket | AISSTREAM_API_KEY (free at aisstream.io) |
| AISHub data exchange | Latest vessel positions JSON | AISHUB_USERNAME (run and share an AIS receiver) |

## Integrated (10)

| Source | Provider | Class | State | Age | Response | License | Known limitations |
|---|---|---|---|---|---|---|---|
| [Live aircraft positions (adsb.fi, fallback adsb.lol)](https://github.com/adsbfi/opendata) | adsb.fi / adsb.lol | live | error | – | ~0.2 s HTTP, position a… | adsb.fi: personal, non-commercial use, must cite and link a… | PIA, LADD, military, government, police, medical and unowned rotorcraft are withheld. Private aircraft carry a salted id and no registratio… |
| [Earthquakes](https://earthquake.usgs.gov/fdsnws/event/1/) | USGS | live | ok | 9 d | 0.29 s | US Government work, public domain | Small events can appear hours later, after review. |
| [Wildlife seen in the last 48 h](https://api.inaturalist.org/v2/docs/) | iNaturalist | near-real-time | ok | 19 min | 0.69 to 1.2 s | per observation, mostly CC BY-NC | People excluded by taxon. Positions rounded to 100 m, obscured ones to 0.1 degree and kept obscured. No observer names; photos only when CC… |
| [Asteroid close approaches](https://ssd-api.jpl.nasa.gov/doc/cad.html) | NASA JPL CNEOS | scheduled | ok | – | 0.36 to 0.64 s | US Government work, public domain | Sizes are a range inferred from brightness. |
| [Moon, planets, meteor showers, eclipses](https://www.imo.net/) | Computed (Meeus; JPL approximate elemen… | scheduled | ok | 0 s | – | own computation | Moon 0.02 degree, planets a few arcminutes; planet magnitudes rough. |
| [Satellites overhead and ISS/Tiangong/Hubble passes](https://celestrak.org/NORAD/documentation/gp-data-formats.php) | CelesTrak + local SGP4 | live | ok | 0 s | 0.46 to 3.8 s | free, credit CelesTrak (as commonly published by the provid… | Basis is estimated. Near-Earth orbits only. Elements refreshed every 6 h (limit 1 per 2 h). Reboosts shift passes by seconds to minutes unt… |
| [Grand River Transit buses](https://webapps.regionofwaterloo.ca/api/grt-routes/) | Grand River Transit, Regional Municipal… | live | ok | 10 s | 967 ms | Region of Waterloo Open Data Licence. Use is allowed, inclu… | The unsuffixed vehiclepositions URL is not used; it was stale when last checked. Trip updates and service alerts are not drawn by this poll… |
| [ION light rail](https://webapps.regionofwaterloo.ca/api/grt-routes/) | Grand River Transit, Regional Municipal… | live | ok | 43 s | 195 ms | Region of Waterloo Open Data Licence. Use is allowed, inclu… | The unsuffixed vehiclepositions URL is not used. Trip updates and service alerts are not drawn by this poller. |
| [Open Waters AIS](https://openwaters.io/api/ais/) | Open Waters | live | ok | – | 320 ms | Free personal use, beta, no SLA. Volunteer-receiver data CC… | Depends on volunteer receivers near the harbor; one station supplies most positions. Aids to navigation and base stations are dropped. Boat… |
| [Current weather at Kitchener (Waterloo)](https://api.weather.gc.ca/?lang=en) | Environment and Climate Change Canada | live | ok | 6 min | 232 ms | Environment and Climate Change Canada Data Services End-use… | The city page does not publish cloud cover, precipitation rate, visibility, or snow depth; those fields are filled from Open-Meteo when tha… |

## Baked into the city (1)

| Source | Provider | License | Result | Limitations |
|---|---|---|---|---|
| [GO Transit static GTFS](https://www.gotransit.com/en/partner-with-us/software-developers) | Metrolinx | Metrolinx Access and Use Agreement. Required lege… | HTTP 200, application/zip, 37,756,254 bytes, last modified 22 Dec 2026. | Live GO vehicles need a Metrolinx access key and a city adapter. The zip is over the 30 MB adapter download cap. UP Express is no… |

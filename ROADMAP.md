# Roadmap

This project is for the Kitchener-Waterloo area: Kitchener, Waterloo, and Cambridge. The work below under "Highest value
next" is that first city. The later sections are the upstream Boston example's roadmap, kept for the engine.

## Highest value next

The direction is a first living city of Kitchener, Waterloo, and Cambridge, built from worldwide open data and the local
feeds that have been checked. Do not invent feeds that were not verified.

1. Add a city folder with `npm run new-city`, using centre 43.4255, −80.4425 and a half-width near 20 km. Then set the
   bounds to south 43.32, west −80.64, north 43.54, east −80.24. Set `units` to `metric`, `tz` to `America/Toronto`,
   replace Pearson with CYKF, and set `geoidM` to −35.9. Confirm `bake.json` names the Ontario extract.
2. Set `CITY` to that folder, bake with the worldwide recipe, and run the app. Confirm streets, the Grand River, the
   airport, aircraft, and Open-Meteo weather before writing adapters.
3. Add GRT buses and ION as two `transit` entries, with registry records, and put both static zips in `bake.json`. Use
   `https://webapps.regionofwaterloo.ca/api/grt-routes/api/vehiclepositions/1` with
   `https://webapps.regionofwaterloo.ca/api/grt-routes/api/staticfeeds/1`, and the same pair ending in `/2` for ION.
   Probe with `npm run probe -- '^transit-'`. Do not use the unsuffixed vehicle-positions URL.
4. Bake the GO static zip so the Kitchener line and the GO bus corridors exist. Add live GO vehicles only after a
   Metrolinx key, in a city adapter that keeps the key out of `city.json` and that can download the 38 MB zip.
5. Replace the weather model with the Kitchener city-page observation or the latest CYKF SWOB, and add a weather-alerts
   adapter once a live alert for `onrm71` is shown to come back from the alerts API.
6. Only after the three cities are recognisable: widen bounds to the townships if wanted, retry the Neuron GBFS feed, and
   consider a custom building bake if the worldwide heights are not good enough.

Safe to leave undone for a first city: building records, the year slider, historic maps, tours, Neuron GBFS until the
feed responds, live GO vehicles until a Metrolinx key exists, and a custom building or LiDAR bake.

## Boston example

The rest of this file is the upstream Living Boston roadmap. It is not the plan for Kitchener, Waterloo, or Cambridge.

The direction for that example is depth: Boston as complete a twin as public data allows.

- **Building records for the other 40 towns**, from the state's parcel files, and Boston's permit history back to 2010.
- **The city to come, further**: hide the buildings a project will replace, and let its models cast shadows.
- **More under the city**: sewer overflow notices (Cambridge, Chelsea, MWRA), depth to bedrock, and lines you can click.
- **Tours, further**: tours of our own from the new layers (the made land, the city to come, 1890 and now), routes that follow the
  streets, and a seat inside the vehicle on a ride along.
- **Subway stations as diagrams**, from the MBTA's stairs, escalators and passages.

Also worth doing:

1. **MassDOT work-zone and TomTom keys** (free). Highway work zones, incidents and observed speeds. Traffic density and the
   closure rules already consume them.
2. **2021 LiDAR** (USGS MA_CentralEastern, on AWS). Replaces 2013-14 heights and trees outside Boston.
3. **Power outages for Boston.** Nothing lawful and public covers Eversource today. ODIN carries National Grid only and is frozen.
4. **Permissions worth asking for:** Amtraker, Massport (cruise and Conley schedules, Logan parking), MassDOT GoTime and cameras,
   NHL and MLB feeds, adsb.fi for public hosting.

## Look

- Verify the renderer on Safari, Firefox and integrated GPUs. So far it has been seen in Chrome on Linux and Windows (Direct3D)
  with discrete GPUs, and on one phone.
- Anti-aliased ribbons for flight and vessel trails; they are one-pixel lines today.
- Ground in the reflection pass, so quays and parks mirror too, not only buildings, bridges, lamps and vessels.
- More landmark materials (Custom House clock, Fenway's wall, Bunker Hill Monument) and a few hand-made roofs.
- Temporal anti-aliasing would let the scene render at a lower internal resolution on very large displays.

## Depth

- 3D cars near the camera, following lanes across intersections.
- Real street-tree species (Boston and Cambridge publish them) for species-true autumn colour.
- Bathymetry under the harbor and tidal flats that dry at low water.
- Bespoke models for landmarks that the city model simplifies; stadium floodlights and crowds.
- Bus predictions, vehicle history ribbons, per-route pages.
- The time slider, further: years for the other towns, better dates than the assessor's for old buildings, and the streets and
  shoreline of the year, not only its buildings.
- Sound: an optional ambient mix driven by weather, harbor and traffic.

## Breadth

- BU, Berklee, MFA, ICA, BSO and Museum of Science calendars have no usable feed today; re-check periodically.
- The "verified, not integrated" table in cities/boston/DATA_SOURCES.md is the queue.
- GTFS-realtime for more regional operators if they publish it.

## Engineering

- WebGPU back end once it earns its place.
- Real-device testing on integrated GPUs, iOS and Android. Measured so far: a laptop RTX 3060 and phone emulation, plus one
  phone tried by hand.
- Accessibility: the feed, search and panels are keyboard reachable; the scene itself needs a described-list alternative.

## Known weaknesses

- Vehicles run one reporting interval behind reality (5 to 20 seconds for the MBTA), by design.
- Flight origin and destination come from community schedules and are sometimes wrong.
- Some venue coordinates are address-level and capacities are unverified.
- Cameras shared by link reopen the view but not the selected object.
- Adapters for paid or keyed services have not run against their live authenticated endpoints.

# Squawk: parked bugs and plans

Notes for the Squawk ATC game (repo Vicevinnybeats/Squawk, branch claude/clever-carson-op66je, which Vercel deploys to production). Parked: diagnosed only, nothing changed yet. Build when the owner says "start". Last updated 11 Dec 2026.

## Bug 1: the radar is covered by the map in every game mode

**What you see (phone, any position):** only the green street map. No range rings, runways, fixes or aircraft, and the map is not centred on the airport (Brussels Airport sits near the bottom), although the status line says "9 tracks".

**Cause (reproduced, and confirmed in deck.gl's code):**

- The free map (MapLibre, added in the "Free map" commit) is drawn by our own wrapper component `FreeBasemap`, loaded through `next/dynamic`.
- deck.gl only recognises a basemap when the child is react-map-gl's `Map` itself. Only then does it put the map under the radar canvas and hand it the radar's camera (centre, zoom, tilt).
- Our wrapper is not recognised, so the map is drawn on top of the radar canvas and keeps its own camera. It also catches the taps meant for the radar.
- Before the free map there was no basemap without a Mapbox token, so this never showed. The Mapbox `Basemap` wrapper has the same latent bug (Mapbox was never verified in production).

**Fix plan:**

- Give the basemap the camera explicitly: render it as a function child of DeckGL (`({ viewState }) => <FreeBasemap viewState={viewState} />`), or let the wrappers accept and forward the view props to `MapGL`.
- Put the map under the radar (absolute, full size, below the canvas) with no pointer events, so the radar keeps the taps.
- Same change for the Mapbox `Basemap`.
- Check on a phone viewport: rings, runways and aircraft visible over the map; map centred on the airport; map follows pan, zoom, 3D tilt and the recenter/zoom buttons.

## Bug 2: Ground has no real taxiways

**What you see:** Ground shows only the schematic runway bars, not the real airport layout (taxiways, aprons, gates, terminals) like the SkyWatch and Line Up and Wait screenshots.

**Cause (checked on the live site):** `/api/surface?icao=EBBR` on production returns `available: false`, reason "OpenStreetMap unreachable". The server cannot reach either public Overpass server (overpass-api.de, overpass.kumi.systems) from Vercel, so no taxiway data ever loads; the exact error is not logged. All the new ground drawing (taxiway lights, stop bars, 3D buildings, taxiway names, gates) depends on this data, so none of it shows live. It was only tested in the sandbox with a made-up airport. Also, ground aircraft movement is scripted and does not follow taxiways at all.

**Fix plan:**

- Stop depending on Overpass while playing: fetch the OpenStreetMap layout of all ten airports once with a script and keep it in the repo as data files (OpenStreetMap data is free to use with attribution, ODbL). The game then loads instantly and always has the layout. Keep the live fetch only as a fallback, with more mirrors and the real error logged.
- Draw it like a real airport diagram in the green style: taxiway surfaces at real width, aprons, stands with numbers, terminals, runway edges and numbers, holding points with stop bars. References: SkyWatch (single-colour look, but green) and Line Up and Wait (ideas only, not copied; screenshots not stored in the repo).
- Make ground aircraft move along the real taxiways: build a taxi graph from the OpenStreetMap taxiway lines, route departures gate to holding point and arrivals runway exit to gate, and move them along it. This also unlocks the drawn taxi-route preview and named taxi instructions ("taxi to holding point 25R via C, A").
- Add runway length from the data, so the wind table can show length and "no airliners" for short runways.
- Run the whole test suite (fairness at all ten airports) after the movement change.

## Other open items

- Gemini voices (Google AI Studio): not built. Needs the owner's API key (kept server-side); the free tier's limits are low and unclear; free-tier requests may be used by Google to improve its products. Kokoro in the browser plus the recorded voice pack stay the default.
- Live OpenSky still shows SIM on Vercel (likely blocked); needs a screenshot after redeploy.
- Not yet verified in production: Neon connection, live OpenSky, real METAR, Mapbox basemap.

## Already built (Dec 2026)

One-OK command panel, hidden pause, Solo difficulty, emergencies, player callsigns, live games list, achievements, ranked always-on world with leaderboard, guided first game, push-to-talk, free MapLibre map, radar sweep follows the airport, 2D/3D radar and ground views with recenter and zoom buttons, ground status lines, landing-clearance countdowns, Tower sequencing hints, pushback tail left/right, go-around preview, wind table per runway.

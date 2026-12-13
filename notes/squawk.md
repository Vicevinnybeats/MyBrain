# Squawk: parked bugs and plans

Notes for the Squawk ATC game (repo Vicevinnybeats/Squawk, branch claude/clever-carson-op66je, which Vercel deploys to production). Parked: diagnosed only, nothing changed yet. Build when the owner says "start". Last updated 13 Dec 2026 (quit button and real map look added).

## Fixed 13 Dec 2026: the radar was covered by the map

The street map was drawn on top of the radar and had its own camera (zoomed out to the whole world on desktop, off-centre on the phone). Cause: deck.gl only treats a child as the basemap when it has a `mapStyle` prop; our wrapper components had none. Fixed in Squawk commit c773d89: the wrappers get `mapStyle`, take the radar's camera and sit under the radar. Tested on phone and desktop sizes with a stand-in map (the real tile server is blocked in the build sandbox), not yet on the live site with real tiles.

## Parked: Ground with real taxiways (owner: "park that for now", 13 Dec 2026)

Owner wants real taxiways like in real life, at least for certain airports.

### Why there are none now

**What you see:** Ground shows only the schematic runway bars, not the real airport layout (taxiways, aprons, gates, terminals) like the SkyWatch and Line Up and Wait screenshots.

**Cause (checked on the live site):** `/api/surface?icao=EBBR` on production returns `available: false`, reason "OpenStreetMap unreachable". The server cannot reach either public Overpass server (overpass-api.de, overpass.kumi.systems) from Vercel, so no taxiway data ever loads; the exact error is not logged. All the new ground drawing (taxiway lights, stop bars, 3D buildings, taxiway names, gates) depends on this data, so none of it shows live. It was only tested in the sandbox with a made-up airport. Also, ground aircraft movement is scripted and does not follow taxiways at all.

### Plan

- Start with a few airports whose OpenStreetMap layout is complete (check each against the real airport diagram), then the rest.
- Stop depending on Overpass while playing: fetch the OpenStreetMap layout of all ten airports once with a script and keep it in the repo as data files (OpenStreetMap data is free to use with attribution, ODbL). The game then loads instantly and always has the layout. Keep the live fetch only as a fallback, with more mirrors and the real error logged.
- Draw it like a real airport diagram in the green style: taxiway surfaces at real width, aprons, stands with numbers, terminals, runway edges and numbers, holding points with stop bars. References: SkyWatch (single-colour look, but green) and Line Up and Wait (ideas only, not copied; screenshots not stored in the repo).
- Make ground aircraft move along the real taxiways: build a taxi graph from the OpenStreetMap taxiway lines, route departures gate to holding point and arrivals runway exit to gate, and move them along it. This also unlocks the drawn taxi-route preview and named taxi instructions ("taxi to holding point 25R via C, A").
- Add runway length from the data, so the wind table can show length and "no airliners" for short runways.
- Run the whole test suite (fairness at all ten airports) after the movement change.

## Parked: a visible Quit button (owner, 13 Dec 2026)

The owner cannot find a way to leave a game on the phone. Today the only way out is "Back to menu" inside the ⋯ menu (and "End shift" there in ranked), which is easy to miss.

Plan:

- A Quit button always visible in the game's top bar, on phone and on PC (an "✕ Quit" chip next to the position chip; on the phone it must fit the narrow top bar).
- Ask "Leave this game?" first, so a mis-tap does not end it. In a ranked shift say what happens ("ends your shift; under 10 minutes counts as a loss").
- Solo: leaving ends the game and shows the debrief. Multiplayer: leaving frees the position for someone else. Ranked: logs off.
- Keep "Back to menu" in the ⋯ menu as well.

## Parked: real-looking maps instead of all green (owner, 13 Dec 2026)

The owner wants the radar and Ground to look like a real map, like the games in their screenshots, instead of the green radar style. References (screenshots shared 13 Dec 2026, not stored here; ideas only, not copied):

- Line Up and Wait (radar and ground): a normal coloured map underneath (land, water, roads, town names); real airport diagrams built from the FAA diagram; at night a dark map with lit aprons, taxiway centreline and edge lights, red stop bars; daytime grey runways with white markings, yellow taxiway lines, stand lines at the gates; white rounded data tags ("UPS2345 B763 / Broken down, the tug's on its way"), amber tags for aircraft waiting on you, a purple tag for the selected one with "Tight before DAL1478 · 0:06"; the go-around path drawn in green; pushback tail left/right drawn as a green curve; a runway picker with cards per runway end (headwind/tailwind, crosswind, length, "no airliners").
- SkyWatch (3D): a light map with the airport in soft colours (green grass, grey taxiways with yellow lines, blue-grey terminal blocks), or a single-colour sepia version; aircraft as pointed cone markers; white tags with a red edge (callsign, GND/level, heading, speed, type); buttons for layers, 3D, globe, recenter, fullscreen; a GND to FL180 altitude bar.

Plan:

- A map style choice (keep "Radar green" as an option): "Real" day map and "Night" map, both from free OpenStreetMap tiles (OpenFreeMap has free coloured styles: liberty, bright, dark), no account or key.
- Recolour our own layers per style: runways grey with white markings, taxiways with yellow centrelines, aprons light grey, terminals as 3D blocks; aircraft as white or yellow pointed markers; tags as light rounded cards with dark text; alerts keep amber/red.
- Ground uses the same style and needs the real airport layouts (see the taxiways item above): without them there is nothing realistic to draw.
- Check every alert and text colour is still readable on both a light and a dark map, on the phone.

## Other open items

- Gemini voices (Google AI Studio): not built. Needs the owner's API key (kept server-side); the free tier's limits are low and unclear; free-tier requests may be used by Google to improve its products. Kokoro in the browser plus the recorded voice pack stay the default.
- Live OpenSky still shows SIM on Vercel (likely blocked); needs a screenshot after redeploy.
- Not yet verified in production: Neon connection, live OpenSky, real METAR, Mapbox basemap.

## Already built (Dec 2026)

One-OK command panel, hidden pause, Solo difficulty, emergencies, player callsigns, live games list, achievements, ranked always-on world with leaderboard, guided first game, push-to-talk, free MapLibre map, radar sweep follows the airport, 2D/3D radar and ground views with recenter and zoom buttons, ground status lines, landing-clearance countdowns, Tower sequencing hints, pushback tail left/right, go-around preview, wind table per runway.

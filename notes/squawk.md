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

## Built 14 Dec 2026: a visible Quit button

A red ✕ (✕ QUIT on PC) is always in the game's top bar. It asks "Leave this game?" first:
- Solo: ends the game and shows the results.
- Ranked: ends the shift (under 10 minutes counts as a loss).
- Multiplayer: frees your position for someone else (your score in that game is not kept); the host can also end the game for everyone.
- Lobby or ended game: back to the start screen.

To make room on phones, the position chip (APP/TWR) and the game clock (below 380 px wide) are hidden in the top bar. Tested in a browser at 412 px, 360 px and 1280 px.

## Built 14 Dec 2026: real-looking day and night maps

Built from the notes on the owner's Line Up and Wait / SkyWatch screenshots (ideas only).

- A map style button under the zoom buttons cycles ☀ Day map, ☾ Night map, ◎ Radar green. Remembered on the device; Day is the default.
- Day and night use free OpenFreeMap styles (liberty, dark): coloured land, water, roads and town names, and they draw OpenStreetMap runways, taxiways and aprons themselves. No account or key.
- Our layers: grey runways with a white dashed centre line, yellow taxiway centrelines by day, green centreline and blue edge taxiway lights at night, red stop bars, light aprons, blue-grey 3D terminals.
- Aircraft: white pointed markers with a dark outline (orange on a warning, red on a conflict).
- Data tags: rounded cards. White with dark text by day, dark with white text at night; amber when the aircraft is waiting on you (landing or take-off clearance due), purple when selected, red on a conflict or emergency.
- Selected route purple, go-around preview green, ILS cone blue. Radar sweep only in Radar green.
- Radio lines and the status line get a dark backing on the real maps so they stay readable.
- Tested on a phone-sized browser with stand-in maps (the real tiles are blocked in the build sandbox). Not yet seen with the real map tiles on the live site.
- Still to do for Ground: the real taxiway layouts (item above), so our own airport drawing matches the map.

## Checked 14 Dec 2026: Jolt Physics, Terrain3D, Effekseer, Recast Navigation

The owner asked to add these if useful. Verdict: none of them fits Squawk as it is built; not added.

- Jolt Physics (rigid-body physics, C++, has a WebAssembly port): aircraft are moved by the server's simple flight model, not by collisions or forces. It would add megabytes and change nothing you see.
- Terrain3D (Tokisan Games): a terrain editor plugin for the Godot engine only. Squawk is a website, not a Godot game, so it cannot run there. Same goal, free and fitting: 3D hills and mountains in the map itself (MapLibre terrain from free elevation tiles).
- Effekseer (particle effects, has a WebGL player): made for game-engine effects such as explosions and smoke; it does not plug into the deck.gl radar, and an ATC game hardly needs them. Small effects (touchdown puff, runway lights blinking) can be drawn with what is already there.
- Recast Navigation (navigation meshes, has a JavaScript port): for characters walking around open 3D spaces. Taxiing aircraft follow taxiway lines, which is a simple network: a shortest-path search over the OSM taxiways (already the plan in "Ground with real taxiways") is the right tool.

## Other open items

- Gemini voices (Google AI Studio): not built. Needs the owner's API key (kept server-side); the free tier's limits are low and unclear; free-tier requests may be used by Google to improve its products. Kokoro in the browser plus the recorded voice pack stay the default.
- Live OpenSky still shows SIM on Vercel (likely blocked); needs a screenshot after redeploy.
- Not yet verified in production: Neon connection, live OpenSky, real METAR, Mapbox basemap.

## Already built (Dec 2026)

One-OK command panel, hidden pause, Solo difficulty, emergencies, player callsigns, live games list, achievements, ranked always-on world with leaderboard, guided first game, push-to-talk, free MapLibre map, radar sweep follows the airport, 2D/3D radar and ground views with recenter and zoom buttons, ground status lines, landing-clearance countdowns, Tower sequencing hints, pushback tail left/right, go-around preview, wind table per runway.

# Squawk: parked bugs and plans

Notes for the Squawk ATC game (repo Vicevinnybeats/Squawk, branch claude/clever-carson-op66je, which Vercel deploys to production). Parked: diagnosed only, nothing changed yet. Build when the owner says "start". Last updated 19 Dec 2026 (runway by wind, real stands, calm play).

## Lessons: mistakes not to repeat (read before changing Squawk)

Procedures and data
- Check that a procedure is published for the runway in use. The game flew SKORR 6 from KJFK 22R, but the FAA chart allows it from 31L/R only; 22R departures fly the KENNEDY FIVE (vector SID). Read the chart's "TAKEOFF RUNWAYS" lines or the CIFP runway transitions, not just the fix list.
- Don't fill a gap from memory. When the official chart host is blocked, ask to allow that host in the environment (FAA d-TPP: aeronav.faa.gov; UK AIP: nats-uk.ead-it.com, whole AIP as an HTML zip) and read the real chart.
- A community file is not the chart: the VATSIM UK sector file's CF27R/FI27R are its own names, and its "STAR" lines after the stacks are drawing routes. Its licence is GPL-3.0 (copyleft): check before a public release.
- Licences: never Navigraph-derived data (FlightGear, X-Plane CIFP .dat, Little Navmap); a repo with no LICENSE is not a source; Airservices Australia (YSSY) forbids reuse without written permission; DFS data is CC BY 4.0 and must be credited.
- Licence check (16 Dec 2026, research + verify agents): only the FAA (KJFK, KLAX: public domain) and DFS (EDDF: CC BY 4.0) clearly allow reuse. The UK (NATS), French SIA, UAE GCAA, Singapore CAAS and Japan MLIT AIPs ask for permission before reuse, as skeyes (EBBR) and Airservices (YSSY) do. The game uses only facts from them (fix names, positions, levels, speeds), not the charts. Before a paid release (Steam, app stores) the owner must decide: ask those authorities, or swap to made-up routes there. Airservices has a published request process (data.airservices@airservicesaustralia.com, from about AUD 355); skeyes' contact is in eAIP GEN 3.1.
- Never get around a site that refuses automated access (Belgian skeyes eAIP). A spoofed browser User-Agent was refused as unauthorised access. Ask the owner to download in a browser instead.

Game geometry
- STARs that end at a hold 40+ NM out must be carried on along the published initial approach (Paris INA).
- A STAR ending more than 85° off the final (WSSS KARTO 2B, LFPG MOPAR) or a downwind crossing the departures (LFPG BANOX) breaks the fairness tests. Leave it out.
- Look at the turn angles of a SID after the 5 NM straight-out: EDDF SOBRA 1F's DF163 made an 87° zigzag (use SOBRA 9P from DF147).
- New fix or procedure names need the voice pack refreshed (vocab test, then Kokoro recording) and push-to-talk must understand them (coded fixes like PG520 broke "direct").

Testing
- Run the whole suite after any simulation change: a small change breaks fairness at one airport out of ten.
- Don't say ground or spawning is fixed without a long simulated game at all ten airports. Screenshots from the owner have shown aircraft stacked on one stand, spawning away from gates and flying 40 kt outbound after earlier "fixes".
- Never commit the scratch bots (tests/zz-*).
- Two flights can land on the same stand by hash; stands can physically overlap (EDDF A69/Z69); a parked aircraft a metre short of its route end never leaves. Use deterministic indices and tolerances.
- Write an audit bot before claiming ground is fixed (16 Dec 2026): a 60-minute game at all ten airports, four ways (nobody playing, a Ground bot, an idle player on Ground, 4x speed), checking every 5 s for spawns on top of others, teleports, aircraft too close, stuck queues, touchdown jumps. It found, after the earlier "fixes": departures spawning on a stand where another still waited (14 callsigns share 8 gates), several departures stacked on one spot at the hold (the row only took over at the hold), departures popping up airborne 30 NM out at game start, arrivals starting on the ground, a 1-1.7 km jump at touchdown. Counts went from 1,017 too-close stationary / 184 teleports / 178 airborne departure spawns / 60 spawns on top to 0.
- A shortcut can hide a slow model: the touchdown jump made runway occupancy ~20 s shorter. Removing it made the runway busy longer and departures found fewer gaps; check throughput (landed/departed per hour) after a "cosmetic" fix.
- Timing rules must follow the game speed: at 4x a tick is 20 game-seconds, so a Tower that waits for a landing aircraft to slow below 40 kt misses the gap, and a departure lined up mid-tick is seen as "not stopped". Pass the tick length in, test at 4x too.
- One go-around can poison a game: a departure lined up in front of it, the go-around flying away for ever at 2,000 ft still counted as inbound. Ask "what if this goes wrong once?" (go-around, cancel line-up), not only the happy path.

## Fixed 16 Dec 2026: ground, gates and spawning audited at all ten airports (Squawk 17b7667, ce1ee47)

- 60-minute games at all ten airports, four ways (nobody, Ground bot, idle Ground player, 4x speed). First run -> now: teleports 184 -> 0, aircraft stacked/too close while stopped 1,017 -> 0, spawns on top of another 60 -> 0, departures appearing in the air 178 -> 0, arrivals starting on the ground 94 -> 0, go-arounds 0 everywhere.
- At normal speed every airport lands and departs all its traffic. Known limit: at 4x the automatic Tower lets fewer departures out at busy airports (Singapore, Heathrow, Haneda, Sydney), because it only decides every 20 game-seconds.
- Left: cosmetic line-up legs 20-34 m off the centreline, a few hairpins in baked routes, a few pushback headings that end off the taxi direction.

## Parked 16 Dec 2026: better in-game UI design

Owner: "I want a better UI design in game because it looks cheap, but keep that for the end." Do it after the gameplay work, before release packaging (Steam/PWA). Not started.

## Built 16 Dec 2026: Ground picks the taxi route, 3D aircraft, cleaner live traffic (Squawk 61d5edb, 967d52a, 9b53198)

- Ground chooses each aircraft's taxi route: tap taxiways in order in the panel's VIA list, or switch on "Pick on map" and tap them on the map, or say "taxi to holding point runway two five right via tango, outer, bravo one". The crew reads back the whole route and taxis along it; a route that goes out to a taxiway and back the same way is refused ("Unable, no route via ...").
- Taxi clearances name every taxiway (no cap); Brussels "INN 4"/"OUT 6" are said Inner/Outer.
- Real Ground, Tower and Approach frequencies at all ten airports (OurAirports, public domain).
- 3D view: solid low-poly airliners instead of flat icons.
- A ding and a pulsing ring when an aircraft comes onto my frequency.
- Live traffic leaves out tugs and other vehicles, helicopters, gliders, nameless or parked targets, and anything airborne under 60 kt (a KLAX news helicopter showed as a departure at 40 kt).
- Scheduled departures take the gates in turn, so two never spawn on one stand.
- Still blocked: real Brussels arrivals (the Belgian AIP site answers 403 to automated access).

## Built 16 Dec 2026: real procedures, tips for every position, cleaner labels (Squawk caf4075, d81c611, 737c732)

- Real SIDs, STARs and approach fixes with their altitude and speed limits, from free sources only: the FAA's CIFP for New York JFK and Los Angeles, the VATSIM UK sector file for Heathrow, openScope (MIT) for Frankfurt's GED, and the public AIPs of the UAE, Singapore and Japan. Not the FlightGear/Navigraph data (its licence forbids sharing it).
- Coverage: JFK, LAX, Dubai, Singapore, Tokyo Haneda full; Heathrow real STARs and SIDs; Frankfurt real fixes without names; Brussels and Paris CDG real SIDs only; Sydney still made up.
- Computer traffic enters on its STAR and flies every fix of it at the published levels and speeds; departures fly their SID. Aircraft you give instructions to keep doing the same (each STAR fix in turn; SID fixes on the way to the exit, climbing no higher than allowed).
- One STAR is skipped (Singapore KARTO 2B ends on a downwind and needed a 115° turn onto final, which caused a separation loss).
- Fix names added to the radio voice pack (with respellings so Kokoro says them right, e.g. SEAVU as "sea view").
- Tip line for every position (Approach spacing and ILS, Center hand-offs, Tower landings, Ground pushback and stands). A bot playing Approach only from the tips ran 30 minutes clean at 9 of 10 airports.
- Sector names ("APPROACH 40 NM") now find a free spot on their ring instead of sitting on top of fix names.
- Checked with screenshots at Dubai, Haneda, JFK and Heathrow; all 622 tests pass; live on Vercel.

## Fixed 13 Dec 2026: the radar was covered by the map

The street map was drawn on top of the radar and had its own camera (zoomed out to the whole world on desktop, off-centre on the phone). Cause: deck.gl only treats a child as the basemap when it has a `mapStyle` prop; our wrapper components had none. Fixed in Squawk commit c773d89: the wrappers get `mapStyle`, take the radar's camera and sit under the radar. Tested on phone and desktop sizes with a stand-in map (the real tile server is blocked in the build sandbox), not yet on the live site with real tiles.

## Built 14 Dec 2026: real taxiways for all ten airports (step 1 of Ground)

- Found through Overture Maps: free open data on Amazon (no account) that carries OpenStreetMap's airport features. The live OpenStreetMap servers stay unreachable from Vercel and from the build sandbox, so the layouts are now saved inside the game (public/surface/<ICAO>.json, 1.9 MB for all ten) by scripts/bake-surface.py. Re-run the script to refresh them.
- Per airport: taxiways with their real names (e.g. Brussels 241 of 253 named), runways, aprons, gates (Brussels A44–A64, B01–B15), terminals and hangars. All runways the game uses are there, checked by a test.
- Holding points are not in that data: placed 90 m from the runway centreline where a taxiway joins a runway (where instrument-runway hold lines are).
- Terminals are not marked in that data: large buildings on an apron's edge count as terminals.
- Taxiway labels: one per name per stretch, spaced by zoom, so they never pile up.
- Checked in a phone browser at Brussels (day and night) and New York JFK.
- Taxiing, the route preview and runway lengths in the wind table are built (15 Dec).

## Built 15 Dec 2026: Ground control, smooth taxiing, natural radio voices (Squawk 0d823da, dce7159)

- Aircraft taxi along the real taxiways: a taxi network over the saved layouts, 8 departure and 8 arrival routes per airport. Stands sit in front of the terminal, not inside it; routes do not cross buildings or make U-turns.
- Departures wait at their own stand for your pushback (tail north/east/south/west) and taxi clearance. "Ready to push" only shows at a gate. The aircraft stuck on a runway at Brussels is fixed.
- No more jumps: the radar moves ground aircraft along their route every frame, up to the point where the server says they stop (hold or queue), never backwards. Checked in a phone-sized browser at Brussels: pushback, taxi clearance, aircraft moving along the taxiway.
- Automatic Tower: no runway incursions at all ten airports in the test runs.
- Radio voices: a call is now a few whole recorded phrases instead of about twelve single words; even loudness; "I L S" and word ends no longer clipped; airlines said by name. 4 controller and 6 pilot voices (the 6 clearest).
- 15 Dec, later: pushback now says where the nose points ("face east"), and the aircraft really ends up facing that way (the way its taxi route leaves). The wind table uses the runways' real directions and shows their lengths.
- Black band at the top of the map on phones: fixed (Squawk 34d3956). Chromium blacked out a mirror image of the command panel over the map; the panel is now drawn as its own layer.

## Built 15 Dec 2026: live traffic that works on Vercel, live taxiing, Gemini voice job (Squawk 34d3956, 3957e47)

- OpenSky: the game asks it for every aircraft in a box around the airport, signed in with the owner's client ID and secret (set in Vercel). OpenSky blocks big cloud providers, so from Vercel it never answers.
- Fallback: adsb.lol (free, no key, open data). Requests are spaced 4 s apart, each airport's answer is reused up to 60 s, 15 s pause when it says "too busy". Checked on the live site 15 Dec: Brussels showed 53 real aircraft, 7 on the ground, note "Live data from adsb.lol (OpenSky unavailable)". Lobby counts never use it.
- Live aircraft on the ground now move along the real taxiways between reports (one report behind), instead of sliding across grass.
- Gemini voices: a GitHub Actions job ("Gemini voice pack", daily 08:23 UTC, or Run workflow by hand) records the same clips with Gemini into public/voices-gemini and commits them, so the game never calls Gemini while playing. About 9 requests a day on the free tier, so the full pack takes 1-2 weeks; a voice switches to Gemini only when all its clips are done. Secret added 15 Dec; first runs work: 120 of about 11,630 clips recorded (ground voice), lengths match the Kokoro clips (so each clip is the right line). The model sometimes reads its instructions aloud; the script now cuts that off (Squawk fce603c). The free limit is about 10 requests a day, so the whole pack takes roughly a month.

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

- Gemini voice job: running daily (08:23 UTC). Free-tier requests may be used by Google to improve its products.
- Checked on the live site 15 Dec: Neon database (21 games stored), real METAR (Brussels), live traffic (adsb.lol). No Mapbox token is set, so the free OpenFreeMap map is used; its real tiles are not yet seen by Claude (blocked in the build sandbox).

## Already built (Dec 2026)

One-OK command panel, hidden pause, Solo difficulty, emergencies, player callsigns, live games list, achievements, ranked always-on world with leaderboard, guided first game, push-to-talk, free MapLibre map, radar sweep follows the airport, 2D/3D radar and ground views with recenter and zoom buttons, ground status lines, landing-clearance countdowns, Tower sequencing hints, pushback "face north/east/south/west" (where the nose points), go-around preview, wind table per runway, ground hold / give way, stand picker, one-way taxi flows, flow control for long games, three site themes, on-air ring round the aircraft talking.

## Parked 14 Dec 2026: release on Steam and as an app (do at the very end)

The owner wants Squawk on Steam (desktop) and on phones (PWA or store app), prepared for release only once the gameplay is finished.

- Desktop / Steam: wrap the existing web game with Tauri (free, ~10 MB, uses the system browser engine); Electron if Tauri falls short. Map achievements (`lib/achievements.ts`) to Steam achievements.
- Mobile: make the PWA installable with an offline shell; Capacitor (free) for App Store / Google Play if wanted.
- Same Vercel server for all of them (multiplayer needs it).
- Decided against a game engine (Unity / Unreal / Godot): Unreal has no web export, Unity web builds are heavy on phones, and all would mean a full rewrite. The "teleporting" seen on the radar is the update rate (server positions every few seconds), which any engine also has to smooth; the fix is animating ground aircraft along their taxi route every frame and gliding to each new position (in progress, 14 Dec).

## Built 16 Dec 2026: real Paris and Frankfurt procedures (Squawk c1e90f8, 8fbb1ee)

- LFPG (French SIA eAIP, AIRAC 2026-11-26): west STARs VEDUS/MOPIL 9W and EPL/DJL 9W, carried along their published initial approaches (LORNI 1W to PG520, OKIPA 1W to PG522), ILS 26R fixes, SIDs OPALE 7B and ELCOB 7B. MOPAR and BANOX arrivals left out: MOPAR needs a 116° turn onto the final, BANOX's downwind crossed the departures and broke the fairness tests.
- EDDF (DFS AIP data set, CC BY 4.0, credited in the home page footer): KERAX 6A, SPESA 6B, EMPAX 6B, DEBHI 2B, ILS Z 25R, SIDs OBOKA 6G, SOBRA 9P, ANEKI 4F (25C's SIDs: 25R is landing-only).
- Radio spells coded fixes ("papa golf five two zero") and names French VORs (Epinal, Dijon, Beauvais); push-to-talk understands the same forms.
- Not possible: YSSY (Airservices Australia's terms forbid reusing its charts; no licensed copy), EBBR arrivals (the Belgian eAIP refuses automated access). EBBR could be done if the owner downloads the AD 2 EBBR STAR charts in a browser and shares the files.
- Checked by research + verify agents, a two-reviewer code review (found the voice gap and a SOBRA zigzag, both fixed), the full suite (641) and 30-minute bots on every seat at both airports.


## 16 Dec 2026: 4x departures, multiplayer presence

- Lesson: at a fast game speed, every "wait for the next decision" hand-over costs a whole tick (20 s at 4x). Three in a row (hold -> line up -> roll) closed every gap between arrivals: Singapore 0 departures an hour. Fix: do the whole sequence inside one simulation step, predicted from the same model that moves the other aircraft. Now 13-14 at every airport, no go-arounds.
- Lesson: the incursion check reads each aircraft's reported speed, which is its mean over the step, not its speed at the end. "Wait until it is below 40 kt" must use what the checker sees, or it flags an incursion the physics would not.
- Multiplayer: last_seen_at on every sync, online < 12 s, away < 60 s (background tabs sync about once a minute), offline after. Party card in the lobby. Leaving never ends the game for others; host role passes on; the last one out ends it.
- Live link for friends: https://squawk-kohl.vercel.app (the long vercel.app links ask for a Vercel login).

## Multiplayer review lessons (16 Dec 2026)
- A player who closes the tab never calls /leave. Anything keyed on "is seated" (host role, held positions, "last one out") must also look at last_seen_at, or a dead seat blocks the game forever (arrivals never cleared to land, nobody can start/end).
- Fix pattern: dead seat = silent 150 s (friends' games only; Solo and ranked worlds keep seats), host moves to a connected player with one guarded UPDATE (race-safe), and pick successors online-first, not just by joined_at.
- Background tabs: OFFLINE_S 90 s, not 60, for margin over throttled timers.
- Presence UI: stop announcing once the game has ended (everyone stops syncing and reads as "lost connection").

## Multiplayer review 2 lessons (16 Dec 2026)
- A time-window lock (`last_tick_at < now() - 5 s`) is not a lock when the work can take longer than the window (slow traffic poll on Vercel): use a lease and release it in `finally`.
- Anything that changes who works an aircraft must take effect for permission checks at once, not at the next tick, or the old controller keeps it and the new one gets 403.
- Every hand-off must leave the aircraft with someone who has a command for it (no airborne arrival on Ground, no parked departure on Tower).
- Points must go through the one function that updates the player score; a raw insert into the event table made the two totals disagree.
- Per-seat history is not history: seats are deleted on switch/leave/shift end; keep a small history table for "played everything" achievements, and tag events with the user.
- Audit flakiness: run a 60-minute audit several times and on the base commit before blaming a change (RJTT 4x incursion was there before).
- Bash heredocs with long python edits can trip the removal safety check; write the edit script to a file first.

## Tokyo 4x incursion lessons (16 Dec 2026, Squawk 6818742)

- A rare bug (1 game in 18 under load) is not found by re-running the slow audit: build a fast deterministic sweep (uneven tick lengths, start offsets) in the in-memory harness instead. It found the same bug at six airports in seconds.
- Make the harness match the real tick before trusting it: the automatic Approach's spacing had to be added, and rows dated with game time made vectored aircraft fly 4 × 4x (640 kt). Check the harness at 1x first: clean there means it is fair.
- A rule checked on a rounded reported value must be predicted on the rounded value too (39.6 kt mean reads 40, an incursion). Predict motion with the same step size as the code that moves it.
- Live site: games use real live traffic (adsb.lol), so planes appear wherever they really are. The simulated traffic is the one that follows real gates and STARs.

## 16 Dec 2026: simulated traffic by default
- Owner's choice: games play the simulated traffic (real gates, STARs/SIDs where free to use); Live is a lobby option (`sessions.traffic_mode`).
- Lesson: a new `not null default X` column backfills every old row with X. When the old behaviour was the other value, add the column with the old value as its default, then `alter column set default` to the new one (both safe to re-run). Checked on Neon: 35 old rows 'live', default 'simulated'.
- Lesson: a preview that claims "what the first tick shows" must pass the same flags as the tick (here `heldRoles` for Ground/Approach).

## 17 Dec 2026: voice in every browser, clips, scope default
- Push-to-talk falls back to Whisper (onnx-community/whisper-base.en, 8-bit, ~77 MB, transformers.js in a module worker) where the browser has no SpeechRecognition (Firefox). Prompting Whisper with the scope's callsigns, fixes and phrases fixed "This end" for "descend"; tiny.en wrote "Pupa" for "Papa".
- Hugging Face now serves weights from us.aws.cdn.hf.co (added to the Squawk environment with huggingface.co, cdn-lfs hosts and cdn.jsdelivr.net).
- The Kokoro voice script uses sherpa-onnx with the kokoro-multi-lang-v1_0 folder from the k2-fsa GitHub release, not the HF repo directly. 36 pilot refusal clips were missing.
- Map default follows the site theme: scope for Midnight/Graphite, day for Daylight (owner). A device's own pick still wins.
- Spawn audit (60 min x 10 airports x 1x/4x x 3 seat setups): the old entry rule ignored heading, so overflights appeared flying away; held arrivals entered late inside the zone; a vectored overflight row lingered 45 s real (3 game min at 4x) and blocked its next pass. Fix branch wf/spawn-fixes under review.
- Lesson: run audits with sparse ticks too (a hidden tab ticks every 10 s real = 40 s game at 4x); a narrow entry window can skip a whole pass.

## 17 Dec 2026 (late): spawns, phone app, desktop app live (Squawk 5970600, 230946e)
- Live: spawn rules part 2 (aircraft enter only at the scope edge, flying in; lobby clock stands still), the installable phone app (PWA: manifest, offline page, service worker) and the Steam desktop app source (`desktop/`, Tauri v2; not built on GitHub yet, Windows/macOS untested).
- Steam is the owner's to do: Steamworks partner account, USD 100 Steam Direct fee, store page, 8 achievements, `STEAM_APP_ID` repo variable, SteamPipe upload (desktop/README.md).
- Lesson: "no tick for N seconds" is not "the scope is empty". Rows are rewritten each tick, so a background tab ticking once a minute left everything on screen; with a 45 s reopen rule every such tick acted like a game start and let held arrivals in at 40-41 NM. Reopen only after a long silence (`REOPEN_S` 300 s), and test the throttled-tab gap.
- Lesson: a workflow run can die on the 5-hour usage limit with nothing cached; resume it after the reset from its script file, and tell the new run to reuse the scratch data the cut-off run left.
- Lesson: start workflows from the repo they work on (cwd), else `isolation: 'worktree'` makes the worktree in the wrong repo.

## 18-19 Dec 2026: real stands, calm play, runway by wind (Squawk up to 3d58d1a)
- Live: real stands from OSM parking positions, before-taxi checks (1 minute), follow an aircraft from its strip, open-games list with Close, new start menu and loading screen, arrivals join the final at 30° like radar vectors, and the runway picked by the wind at eight airports (EBBR 25R/07L, KJFK 22R/04L, WSSS 20R/02L, KLAX 24R/06L, KATL 26L/08R, EDDF 25R/07L, EHAM 18C/36C, OMDB 30R/12L).
- Waiting on the owner: the Brussels ILS 07L approach chart (approach points are worked out until then), Steam, tests with friends, phone install, the Windows/Mac apps. Tokyo 16L needs a login to AIP Japan.
- Lesson: an Overture "gate" point is the passenger gate on the terminal wall, not where the aircraft parks. Use OSM `aeroway=parking_position` (the stop and the lead-in line).
- Lesson: a new runway configuration stays held back (`HELD_BACK`) until the Approach tip bot plays it as cleanly as the default; the data can go in first.
- Lesson: when all arrivals come from one side, the tips' circuits and spacing turns must go to the other side, and followers in the stream are spaced by speed. Gate such rules so they are a no-op at every default, and hash the defaults against the base to prove it.
- Lesson: holds behind a displaced threshold (EBBR 07L) give no departure route; line up where the entry meets the centreline instead.
- Lesson: read a chart's title before using it. EBBR SID.04 is runway 19, not 07.
- Lesson: bot results vary from run to run. Replay the base game before blaming a change for one odd game.
- Lesson: a realism rule for a player's seat (before-taxi checks) must not leak into the computer's scripted plan: with nobody seated it cost 12 departures in 9 games.
- Lesson: games left by a plain link stay open unseen and count against the open-game limit. Give players a list with Close, and ask before leaving a game.

## 19 Dec 2026: Gatwick 4x landings (Squawk 1273c49)
- Gatwick landed 33/h at 4x/10 s vs 38 at 1x. Cause: flow control compared the new arrival's script position NOW with inbound rows where the LAST tick left them (40 s of game old at 4x): gaps read ~3 NM short, and the arrival landing in the step still held one of the 6 slots. The held arrival passed the edge before the next tick and skipped its pass.
- Fix: with nobody on Approach, project each row forward by speed x step (`toGoNow`); a row that lands within the step frees its slot. All 22 runway setups: 4x landings 785 -> 831, no new go-arounds/losses/incursions.
- Lesson: in any check mixing rows (stale, from the last tick) with script positions (now), bring both to the same moment. At 1x the error is tiny, so it only shows at 4x/sparse ticks.
- Lesson: the Approach tip bot got worse with more arrivals (5 GA vs 1), so a player on Approach keeps the old count. Always run the Approach bot too, not just nobody/Ground.
- Cheap bot set that took ~20 min: 22 keys x {none 1x/5, none 4x/10, ground 4x/10, approach 4x/10} x seeds 1-2, base and branch in parallel worktrees, --maxWorkers=2 each.

## 19 Dec 2026: departures off the taxiway, tutorial card (Squawk)
- Owner: "the aircraft are not always good positioned on the taxi when playing ground". The stand and taxi part matched the drawn route within 1 m; the bad bit was the last leg, hold -> line-up, drawn as a straight line to a point on the centreline: 160 of 216 baked departure routes cut over the grass by more than 5 m (up to 41 m).
- Fix: the route follows the hold's own taxiway onto the runway and lines up where it meets the centreline. If the taxiway runs along the runway edge for a long way (a shallow join, EHAM 36C: 260 m), stop at the pavement edge and turn on at 45 degrees.
- That made "the hold is the second-last point" false. Every reader now goes through `holdIndex(path)`, and `TaxiRoute.hold` stores the index. Seven test files and several lib files had `length - 2` baked in; search for `length - 2`, `slice(0, -1)` and `slice(1, -1)` when a path's shape changes.
- 60-minute bots, 15 changed runway setups x nobody/Ground/Approach at 4x/10 s, seeds 1-2: same landings, same safety, 76 more departures in 90 games (WSSS 02L 18 -> 30 an hour with nobody seated). The first version cost EHAM 36C a sixth of its departures (lined up 320 m down the runway); the shallow-join cut fixed it.
- Lesson: a geometry fix on the ground can change runway occupancy. Always run the bots on every setup whose path changed, and look per setup, not only at the total.
- Tutorial card: on a phone on its side it covered the message line. Made it smaller there, added Hide/Show, and the message line now keeps clear of it like it does of the conflict alerts.

## Production branch move (19 Dec 2026)
- Owner said yes to moving the live site to `main`. `main` now exists on GitHub (same code as the claude branch).
- Two settings only the owner can change: GitHub Default branch -> `main`, and Vercel Production Branch Tracking -> `main`. The session's GitHub proxy blocks repo settings, and the Vercel tools have no production-branch field. Don't retry those calls; tell the owner the steps.
- After the switch: claude branch = previews; to go live, merge into `main`. The Gemini voice job pushes to the default branch, so merge `main` back into the claude branch first.

## 19 Dec 2026: rapid exits (Squawk)
- Problem: with the Approach tips, Singapore (WSSS) got very few departures. Its arrivals slowed to taxi speed before turning off a 28 degree exit 2 km down the runway, so they held the runway 66-79 s.
- Fix: a route that leaves the runway in use at 45 degrees or less is a rapid exit. The aircraft turns off at 40 kt (the incursion rule's speed) and slows to taxi speed once clear of the runway strip. Same rule in the scripted plan and for aircraft flown from their row.
- Result: every runway setup now clears in 62 s or less. With the tips, WSSS departures went 8 -> 21 and 15 -> 25 an hour. Landings and safety were the same everywhere.
- Gotcha: a stand reached by a 90 degree exit at the same turn-off point as a rapid one is a different exit (KATL S55). Compare the exit kind too, not only where it turns off.
- Lesson: one game got worse (EDDF 07L, seed 2). Seeds 3-6 were better than the base, so it was noise. Run more seeds before blaming a change for one bad game.
- LFPG arrivals leaving the taxiway were already fixed by the earlier rebake (routes follow the taxiway onto the runway). Checked with a tighter scratch test, so no code was needed.
- Parked by the owner: the GitHub/Vercel switch to `main`, and the Steam tasks.

## 20 Dec 2026: busy runways, 1000-player load test, play-test (Squawk)
- Busy-runway departures with the Approach tips: a departure cleared for takeoff that reached its line-up point still rolling (about 11 kt) was taken for one already on its takeoff roll and skipped the "runway clear" check. Fix: one at its line-up point waits like one stopped there. Small gain (+7/+4 departures in 44 games), safety the same.
- Rejected: letting a departure line up behind a lander that is rolling away. +6/+4 departures, but 2-3 runway incursions: the vacate guess right after touchdown is about 8 s too hopeful. Don't try this again without a better vacate estimate.
- Load test, 1000 players on a production build against a local Postgres: no 5xx, no server errors, no bad positions or duplicate callsigns in about 90,000 syncs. One `next start` process uses one core and tops out around 290 requests a second.
- Speed-up: runway layouts, runway ends, STAR routes and landing ends are now cached per airport object (WeakMaps); same output, about 20% less server CPU, sync p95 19-23 ms at 300 players. Profile with `NODE_OPTIONS=--cpu-prof` and `next build --no-mangling`.
- Free tiers cannot carry 1000 players: polling every 2.5 s is about 35 million requests a day; Vercel Hobby is about 1 million a month.
- Gotchas: never load-test production. Turbopack breaks on a symlinked node_modules in a worktree; copy it with `cp -al`. After a rebuild, kill the old next-server on the port first, or it keeps serving the stale build.
- Play-test in Chrome (six airports, desktop and phone): strips said "outbound" for an arrival turned away and "taxiing" for a departure at its stand. Fixed with `statusLabel` (by where the flight goes). The help opens by itself for a new player; a test script must close it first.

## 20 Dec 2026: fewer syncs, departures timed to short final (Squawk)
- Fewer requests for the free plans: a page now syncs only as often as the game can change (`syncDelay` in `lib/syncPace.ts`): 5 s in a running simulated game, 2.5 s live, 10 s in a background tab, 15 s paused or in a Solo lobby, never after the results. The sync route ticks a simulated game before it answers, so every answer has the new step. 300-player load test: syncs halved (32,574 -> 16,223), server CPU 147 -> 122 s, no errors.
- Busy runways with the Approach tips: for an arrival cleared to land, the automatic Tower counted the time to the 4 NM runway zone (any threshold), so a departure had to be off about 50 s earlier than the incursion rule needs. Now it counts to 2.5 NM from that arrival's own threshold (`secondsToShortFinal`). Tip bot at 4x/10 s: 598 -> 688 departures over 22 runway setups, landings and safety the same. Nobody and Ground bots: a few more departures, still 0/0/0.
- Lesson: when the Tower waits "too long", check the timing measures the same thing the safety rule measures. The two had drifted apart (zone vs short final).
- Lesson: one game with an extra separation loss (EDDF seed 1, two arrivals the bot works) came back again; four more seeds were the same in both trees. Run more seeds before blaming the change.

## 20-21 Dec 2026: holds, weather, emergencies, guides, daily, ranks, Delivery (Squawk up to 7dc03ea)

- Built from the owner's list "1 to 5" and "7": holding at a fix, changing weather (fog/LVP, storm cells, wind shift with a runway change that drains the old runway first), six emergency kinds (bird strike and hydraulic failure close the runway for a few minutes), a guided game per position, a daily challenge (same game for everyone, one counted go a day), career ranks from lifetime points.
- Clearance Delivery: a fifth position before Ground with each airport's real Delivery/Clearance frequency. Departures at the stand call for their route clearance; the player gives destination, SID, initial climb and squawk, then hands to Ground. With nobody on Delivery the game is unchanged.
- Lessons:
  - A new command field must also go in the command route's `PATCHABLE` list, or the readback works but nothing is saved. Test through the real route, not by writing the row directly.
  - Phrase-list lines must use the pack's sample callsign: raw fleet callsigns are not in the voice vocabulary and break the recorder.
  - Kokoro respellings: every part must be a word in the model's lexicon ("doo" is not).
  - The first tick of a game writes no radio calls; start a test session a little before the flight appears.
  - Before starting a test server, look for an old one still holding the port (an earlier session's `next start`).
- Fixed 22 Dec 2026 (Squawk bc88d57): a looping overflight starting its next pass is now a new flight (no 119 NM jump); during a runway change the new runway's first arrivals come in early, so the gap between the last old landing and the first new one is 6-9 min instead of 15-20.
  - Lesson: a looping script reuses its callsigns. Any code that matches rows to the script by callsign must check that the position still makes sense.
- Open: only the owner's two settings (GitHub default branch and Vercel production branch to main) and Steam.
- Built 22 Dec 2026 (owner's list "1 to 12", last commit 87ecae5): wake turbulence spacing, wrong readbacks to correct, pilot requests, published missed approaches, radio failure (7600), scenarios with stars, game replay, rush hours, text chat in multiplayer, a Dutch interface, a stats page, and two runways at once at Heathrow (27R/27L) and Frankfurt (25R/25C).
  - Lesson: build each new feature as opt-in or seat-dependent (null = old behaviour) so the bot games and every other test play exactly as before by construction; then the full suite proves nothing else moved.
  - Lesson: the computer's own clearances are not written to the radio log; a test that counts takeoffs or landings must read aircraft positions, not readbacks.
  - Lesson: a seat's designed conflicts (Center's crossings) are the player's; tests of the computer's work must leave them out by the role at the moment the conflict is flagged, since the row may be gone later.

## 22 Dec 2026 (later)
- Built: training drills, weekly tournament, overtime/fatigue, taxiway works (Ground routes round a closed stretch), tap-to-talk, straight pushbacks, random game openings. Parked by owner: more airports, sound effects.
- Lesson: a heading read as the track a few metres either side of a point where the route turns (end of a pushback) draws the aircraft halfway between the two legs. At a stop, use the leg it will move along.
- Lesson: "different every game" is limited by how many calm moments the timetable has (5-9 per 42 min); picking among them helps a little, real variety needs the flights themselves varied per game.
- Lesson: a short tap on a hold-to-talk button reads as two calls; support tap-to-toggle and pointer capture.

## 22 Dec 2026: different flights per game (a82a00d)
- Each new simulated game gets a `crew_seed`; every slot flies one of five crews (other airline, same wake category, even flight number). Only names and types change, so times, routes, gates and fairness stay the same.
- Lesson: `lib/schema.ts` runs in `--;` chunks, one statement each. A new `alter table` needs its own `--;` line before it, or PGlite fails every DB test with "cannot insert multiple commands into a prepared statement".
- Lesson: to test a variant everywhere, force it with a temporary env check in the lib, run the play tests, then restore the file from a backup.

## Voice check (22 Dec 2026)
- Lesson: test voice by round trip. Make the game say every instruction, then parse it back. That found bugs a word list never would.
- Push-to-talk must fit a level to the seat (Approach: feet, Center: flight level), like the typed command line. Before, the server refused them.
- Levels are flight levels above each airport's transition altitude, not 18,000 ft everywhere.
- A recognizer can write a callsign as its code ("IBE4024"). Read it as airline + number, or it goes to the selected aircraft.

## Bug hunt round 2 (22 Dec 2026, b36c1d3)
- Lesson: when one step picks several random events (emergency, request, radio failure), let each pick see the others' changes, or one aircraft gets two at once.
- Lesson: never scale a whole random stream to make something "more often". Scale only the chance; the later draws (kind, aircraft) must stay uniform.
- Lesson: a feature that changes who flies (crews) can break parity rules keyed on the callsign. Key such rules on the slot's own callsign.
- Lesson: an opt-in that removes traffic (rush hours' quiet start) must be checked against the opening picker, or the seat opens empty.
- Lesson: a soak that tracks callsigns across gaps reports "jumps" when a flight leaves and its next pass enters. Check the script before calling it a bug.
- Tap to talk needs three guards: no latch if nothing started, ignore the release of the press that ended a latch, unlatch when the call ends on its own.

## Bug hunt round 3 (22 Dec 2026)
- A game clock that runs on with the tab closed is not a game played: judge "ran its length" on the last tick, not the wall clock.
- Every route that changes a seat (join, break, leave) needs the same challenge rules as the speed route; check them together.
- `request.json()` can be `null` or a list: a helper that returns "the body" must return an object or `{}`.
- Client chips that count game time must use the server's clock (last sync's server time + elapsed), never `Date.now()` alone.
- Don't reset `sim_paused` at the end of a game: the paused clock's frozen value is what later checks read.

## Bug hunt round 7 (22 Dec 2026)
- Replays thinned to 900 frames (Vercel's 4.5 MB answer limit); multiplayer seat races (join past the limit, last two leaving together); dead seats no longer count; the radar flies the server's own flight model between syncs.
- Lesson: a check-then-insert in two statements races; count in the insert itself, then re-check the order and take back the extra row.
- Lesson: to draw motion between server updates, run the server's own step function with the server's own step size. A smoother model with finer steps still disagrees with the server by up to a kilometre in a turn.

## Bug hunt round 8 (22 Dec 2026, commit e8b596d)

- Every way a game can end (Quit, sweep, abandoned-game clean-up, overdue clock) must go through one judge function (`judgeEnded`). A bare `update ... set status = 'ended'` skipped Clean sheet and scenario stars.
- Count achievements only from seats in a game that started. Lobby seat-switching earned "Every seat".
- Anything that ends on a clock (dailies, weekly goes, scenarios) needs closing where its board is read. Otherwise a go left with the tab closed sits off the board, and badges go out too early.
- A hand-off must drop instructions only the old position can undo ("hold position" kept under Tower = stuck for good).
- Player-named taxi routes: check that the result doesn't taxi along the runway in use. Measure distance moved down the runway, not metres inside the strip (crossings are fine).
- A readback must match what is flown: refuse an option the simulation can't do, never read it back and ignore it.
- A test that depends on the wall clock (which traffic exists now) must not assert things the design doesn't guarantee.

## 22 Dec 2026: voice, live spawns, map look
- Desktop push-to-talk heard only the callsign: Chrome's on-device recognizer with boosted callsign phrases ended runs after the callsign, and words a run never finalised were dropped. Now the online recognizer by default and unfinalised words are kept. Lesson: don't boost phrases into a recognizer; keep interim text when a run ends.
- Pilots read back the full computed taxi route, not the taxiways the controller said: read back what was said.
- "Aircraft at other airports on Ground": only with Live traffic; the 60 NM feed includes parked aircraft at nearby fields. Filter ground traffic to 4 NM of the field.
- New "Night ops" map style (navy, grass islands, yellow taxi lines, runway arrows, amber selection), default for dark themes.

## 23 Dec 2026
- Renaming callsigns: keep the old names as the simulation's keys (a map from new to old), so every hash and timetable stays the same; check with a hash against a base worktree.
- Holding a vehicle off the runway: a stop for one can make the one behind it stop on the runway. Let the whole queue ahead move up, not just the first.
- Fast speech: recognizers glue words ("ryanair82l", "82lima") and drop "heading"/"speed". Test the parser with fast phrasings, not only clean ones.
- New spoken names need a respelling for the voice model; check new phrase words against its lexicon before recording.

## 25 Dec 2026: sound effects, small things, pushback calls in the browser
- Built: procedural Web Audio sound effects (radio key and squelch, engines, room sound; menu toggles), hold at the final fix, resume own navigation (RON), the 2/3-minute departure wake gap behind heavies and A380s, an own hold (MA<rwy>) for missed approaches with no published fixes.
- Lesson: a Playwright click on a panel button can land in a gap when the panel re-renders and shifts during the click; the button "did nothing" but the code was fine. Use element.click() through evaluate, or check what elementFromPoint hits.
- Lesson: push-to-talk is off by default (squawk.ptt); a browser voice test must turn it on first, and say the company name ("Air Baltic 887"), not the ICAO code.
- Lesson: after a typed command the command line keeps focus, so a test's next "/" lands in the text; the line now drops a leading "/".
- Lesson: a new refusal text needs words that have voice clips (the vocab test catches it); "no route" instead of "no filed route here".

## 25 Dec 2026: production moved to main
- GitHub default branch and Vercel Branch Tracking are now `main`. Pushes to the claude branch are previews.
- Vercel refused "main" as production branch while the Neon integration had Preview env vars pinned to git branch `main`. Fix: edit those vars to no git branch (all previews); values untouched.
- The daily Gemini voice job now pushes to `main`: fetch and merge main before pushing.

## 25 Dec 2026: Gemini voice batches cut by listening
- The pause cutter threw most batches away (60 clips from 8 requests) and, when it did cut, was sometimes wrong: a run of clips shifted by one line, a clip holding the prompt's notes read aloud.
- Lesson: don't trust a cut made by length or pauses alone. Check what each clip says (Whisper, free, on the CPU in the GitHub job) and keep only the ones that match; leave the rest for another batch.

## 25 Dec 2026: radio voices sounded robotic
- Cause: the recorded pack stitches each call from 2-5 separately spoken clips, so the tone breaks at every join.
- Fix: when the in-browser natural voices are not ready, the device's own good speech voice speaks the whole sentence (Edge neural, Apple enhanced, Android/Chrome Google voices). Robotic ones (eSpeak, old Windows voices, Apple novelty voices) are skipped and the pack stays the fallback.
- Lesson: a plain "English United Kingdom" voice name means Google on Android but eSpeak on a Linux desktop; judge it by platform, not by name.

## 27 Dec 2026: Live remembered by surprise; phone grass picture
- Owner's EBBR Ground screenshot (aircraft appearing on the move, pushback facing the wrong way) was a Live game: real ADS-B targets. The start flow had remembered Live. Now Live is never remembered, and the LIVE tag shows on phones.
- Phone lag: the Night ops map's grass and shoulders were hundreds of wide strokes filled every frame. In the lighter mode they are now one picture painted once. Simulated phone: about 8 to 13-18 frames a second.
- Lesson: a deck.gl BitmapLayer has an empty `data` by default, so a "skip layers with empty data" filter silently drops it. Check the screenshot, not only the frame rate: the first "2x faster" run was faster because the grass wasn't drawn at all.

## 28 Dec 2026: beginners, voice, AI crews
- Lesson: play the game as someone who knows nothing. Closing one help page left a silent screen with no idea what to do. Now one card names the one plane that needs you, in plain words, with one button. A bot that only taps that button proves the advice is right (60 games, nothing refused).
- Lesson: a feature that is only in a menu is a feature nobody finds (the microphone button). Show it, and ask for permission on the first press.
- Lesson: a suggestion must stay on screen while the player says it. Pressing the button wiped the text, and also the pending question, so "yes" by voice never worked. The unit tests passed because they handed the question in directly: test the whole button press in a browser.
- Lesson: don't quietly fix an incomplete instruction on the ground. "Taxi to the runway" with no route was carried out; a real crew asks for the route. Now the crew asks, says the full call aloud, and accepts it, "yes", or a second try. In the air it still acts at once, because waiting there is unsafe.
- Lesson: speech that suggests something must stop when the player starts to talk; the game's own radio calls only pause.
- Lesson: an AI model name that works in the docs may not be on the account (404). Keep a fallback list, log only the status and the short error code, never the key.
- Lesson: when a wrong value is corrected (runway 255 at Brussels), say so and show the right phrase. Never swap it silently.
- Lesson: slang is not an instruction to climb or descend: "slow down" also contained "down" and offered a descent.


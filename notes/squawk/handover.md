# Squawk: handover for a new chat

Written 28 Dec 2026, updated 29 Dec 2026. **Claude: read this first, then start. Don't re-read the old chat, and don't read whole files you don't need.**

## The project in short

- Multiplayer air traffic control radar game. Live: https://squawk-kohl.vercel.app
- Code: GitHub `Vicevinnybeats/Squawk` (private). Next.js, Neon Postgres, Vercel, deck.gl.
- The short project guide is `CLAUDE.md` in that repo (loaded by itself). All details are in `docs/notes.md` there: about 330 KB, so **search it (grep) for the topic you need, never read it whole.**
- Past mistakes: `notes/squawk.md` in this repo (MyBrain), the "Lessons" parts.

## How to publish

- Pushing to `main` goes live (1-2 minutes on Vercel). The branch `claude/clever-carson-op66je` only makes previews; the two are kept the same.
- A daily job adds voice clips to `main`: fetch and merge `main` before pushing.
- Before every push: build, type check, lint and the related tests. The full test suite takes long: run it in 3 parts (`npx vitest run --shard=1/3`, and so on).
- `npm run dev` works with no setup (its own test database).

## What the owner wants (rules)

- Short, plain messages, easy to read on a phone. Works fast, likes things pushed live as soon as they are ready.
- Never ask for a password or key in the chat. Never say something works without testing it.
- Free services only, except the owner's own OpenAI key (already set in Vercel, with daily limits in the code).
- The game must be easy for someone who knows nothing about air traffic control.
- No background sounds: they were removed on purpose. Radio voices and alert chimes stay.
- No pull requests unless asked.

## Live now (28 Dec 2026)

- **"Do this now" card**: names the one plane that needs you, in plain words, with a "Do it" button. A robot that only taps this button played 60 games without a refused instruction, conflict or go-around.
- **Microphone button** always shown. OpenAI writes down the speech (falls back to the browser or in-page Whisper).
- **Plain speech** ("can you go to the runway") is understood; wrong runway numbers are corrected openly.
- **Crews correct you on the ground**: "taxi to the runway" without a route is not carried out. The crew says "we need the taxi route" and gives the full call, for example: *KLM 977, taxi to holding point runway 25R via R4, INNER, OUTER, B1*. Repeating it, saying "yes", or tapping "Send it for me" sends it. In the air the crew acts at once, because waiting there is unsafe.
- **Suggestions stay on screen** while you talk, and are **said out loud** in the crew's voice.
- Intro, word list, phrasebook, and Dutch, French and German.

Tested: the new tests, and a phone-size and desktop-size browser with a pretend microphone. The owner tried the microphone with their own voice on 29 Dec: it seems to work.

## Smarter AI pilots: finished and live (commit 8d345bf)

- When the game's own rules can't read a sentence, OpenAI answers as the crew, from that plane's real situation, the wind, the taxi route, the last radio calls and the real procedures (`lib/smartIntent.ts`, `lib/smartIntentServer.ts`, `lib/procedureFacts.ts`, `lib/smartReply.ts`). An answer with an invented plane, number or taxiway is dropped. An AI answer never sends an instruction with something the player did not say.
- Tried on the live site with 11 sentences (Ground and Approach at Brussels): all answered in character, 1.6 to 4.2 seconds. Two weak spots (a false "still boarding", no stand number) were worked on on 29 Dec, see below.
- Sentences not understood are kept 30 days in the table `speech_misses` (no name, no game, no audio); the game says so in the menu and on the beginner card. List the most common ones with `scripts/speech-misses.sql` to teach the game more.
- `OPENAI_LLM_MODEL` in Vercel can choose the model; without it the code tries `gpt-6-luna`, then `gpt-5.4-nano`. Which of the two answers on this key was not checked.

## Done 29 Dec 2026 (live on `main`; also on branch `claude/nice-turing-9vuoam`)

- Full test suite on the live version (e7bc5753): all 2,655 tests pass. On the new version: all 2,662 pass (2 skipped, as before).
- **Going around** (Tower): the card, the tip, the ground list and the phrasebook no longer ask for "cleared to land". The tip says "Going around: nothing to do, it comes back for another try"; the landing call returns once the plane is on final again. Seen in simulated Tower games at Brussels.
- **AI pilots**: they are told their stand and that boarding is finished. A false "still boarding" is dropped, and "where are you parked" gets the stand when it is known. Tried on the live site with the real model: 6 questions to 2 planes at Brussels Ground, all right (stand named, boarding finished), 3.1 to 4.2 seconds.
- **Late AI answers**: not shown after you moved on (new press, tapped option, typed or button instruction). A late instruction is not sent, and the game says so.
- **"Speed up" at the speed limit**: that crew answers "we are at 250 knots already", no more "which aircraft?".
- `speech_misses` read: 13 sentences, 11 of them our own test sentences. The two from a player: "Transavia Air France." and "Air France one two Lima, pushback approved, face." (mic let go too early). The second is read correctly when that plane is on the scope, so nothing to fix yet: too little real play to learn from.
- **Phone graphics error** `deck.gl: assertion failed.` when a game opens: fixed (`frameDue` in `components/RadarMap.tsx` asked deck.gl for its camera before it had started). Checked in a phone-size browser at Approach and Ground, and desktop: no page errors, planes move, a long press still selects.

## Next steps, in this order

1. Read `speech_misses` again after more real play (`scripts/speech-misses.sql`). The rows of 29 Dec with "where are you parked right now", "are you ready for pushback or still boarding" and "why are you not moving" are our own test.

Parked by the owner (29 Dec 2026): do not start these unless the owner asks.

- "Link lost: Request failed (403)" was seen once, in an automated browser on the live site: Vercel's bot protection challenged it after several scripted games in a short time. Never try to get round it; test on a local copy. The firewall settings could not be read, so it is not certain that real players never get it.
- Letting go of the microphone too early: "pushback approved, face" goes without the direction.
- The Windows and Mac apps are built but were never started on a real computer.
- Schiphol charts, Steam account and store page.

## Mistakes from this session, not to repeat

- A suggestion must stay on screen while the player says it. Pressing the microphone wiped the text and also the pending question, so "yes" never worked. The tests missed it because they skipped the button press: test the real button in a browser.
- Don't quietly carry out an incomplete ground instruction: let the crew ask for what is missing.
- Don't hide important things in a menu (the microphone).
- The OpenAI model `gpt-5-nano` is not available on this key (404); `gpt-5.4-nano` works. Keep the fallback list.
- Don't edit files while the full test suite runs in the same folder: use a separate worktree.

# Squawk: handover for a new chat

Written 28 Dec 2026. **Claude: read this first, then start. Don't re-read the old chat, and don't read whole files you don't need.**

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

Tested: the new tests, and a phone-size and desktop-size browser with a pretend microphone. **Not tested:** a real voice on a real phone with the newest version, and the full test suite since commit d9cda62 (only related tests after that).

## Smarter AI pilots: finished and live (commit 8d345bf)

- When the game's own rules can't read a sentence, OpenAI answers as the crew, from that plane's real situation, the wind, the taxi route, the last radio calls and the real procedures (`lib/smartIntent.ts`, `lib/smartIntentServer.ts`, `lib/procedureFacts.ts`, `lib/smartReply.ts`). An answer with an invented plane, number or taxiway is dropped. An AI answer never sends an instruction with something the player did not say.
- Tried on the live site with 11 sentences (Ground and Approach at Brussels): all answered in character, 1.6 to 4.2 seconds. Weak spots: a crew ready for pushback once said it was still boarding; "where are you parked" was answered without the stand number.
- Sentences not understood are kept 30 days in the table `speech_misses` (no name, no game, no audio); the game says so in the menu and on the beginner card. List the most common ones with `scripts/speech-misses.sql` (never run yet) to teach the game more.
- `OPENAI_LLM_MODEL` in Vercel can choose the model; without it the code tries `gpt-6-luna`, then `gpt-5.4-nano`. Which of the two answers on this key was not checked.

## Next steps, in this order

1. Run the full test suite on the newest version and fix what fails.
2. Improve the two weak spots above, then read `speech_misses` after some real play.
3. Tower: a plane that is going around may still show "cleared to land" as its next call on the "Do this now" card. Not checked in the game yet.
4. Small known leftovers: an AI answer that comes late is still shown after you moved on; "speed up" to a plane already at 250 knots asks "which aircraft?".

Waiting on the owner: Schiphol charts (on hold), testing on a real phone, Steam account and store page, starting the Windows and Mac apps once.

## Mistakes from this session, not to repeat

- A suggestion must stay on screen while the player says it. Pressing the microphone wiped the text and also the pending question, so "yes" never worked. The tests missed it because they skipped the button press: test the real button in a browser.
- Don't quietly carry out an incomplete ground instruction: let the crew ask for what is missing.
- Don't hide important things in a menu (the microphone).
- The OpenAI model `gpt-5-nano` is not available on this key (404); `gpt-5.4-nano` works. Keep the fallback list.
- Don't edit files while the full test suite runs in the same folder: use a separate worktree.

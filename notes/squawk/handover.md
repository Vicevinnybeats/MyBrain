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

## Live now (last commit on main: 8d28ac7, deployed 28 Dec 2026)

- **"Do this now" card**: names the one plane that needs you, in plain words, with a "Do it" button. A robot that only taps this button played 60 games without a refused instruction, conflict or go-around.
- **Microphone button** always shown. OpenAI writes down the speech (falls back to the browser or in-page Whisper).
- **Plain speech** ("can you go to the runway") is understood; wrong runway numbers are corrected openly.
- **Crews correct you on the ground**: "taxi to the runway" without a route is not carried out. The crew says "we need the taxi route" and gives the full call, for example: *KLM 977, taxi to holding point runway 25R via R4, INNER, OUTER, B1*. Repeating it, saying "yes", or tapping "Send it for me" sends it. In the air the crew acts at once, because waiting there is unsafe.
- **Suggestions stay on screen** while you talk, and are **said out loud** in the crew's voice.
- Intro, word list, phrasebook, and Dutch, French and German.

Tested: the new tests, and a phone-size and desktop-size browser with a pretend microphone. **Not tested:** a real voice on a real phone with the newest version, and the full test suite since commit d9cda62 (only related tests after that).

## Half done: smarter AI pilots

What the owner asked for: pilots that answer like real people, say when a call was wrong and what to say instead, following real procedures.

- Being built in the server part (`lib/smartIntent.ts`, `lib/smartIntentServer.ts`, new `lib/procedureFacts.ts`, `lib/smartReply.ts`, `lib/speechMisses.ts`): the AI gets each plane's situation, the taxi route, the wind and the last radio calls; it can answer questions; its answers are checked so it can't invent a plane, taxiway or number.
- It also saves sentences the game did not understand (no player name, no audio, deleted after 30 days), so they can be fixed later. **Players must be told about this before it goes live.**
- Status: see "Status of the AI pilots" at the bottom.

## Next steps, in this order

1. Finish the AI pilots: merge with `main`, run the tests, push live, then try about ten real sentences on the live site and read the answers.
2. Run the full test suite on the final version.
3. Small known leftovers: an AI answer that comes late is still shown after you moved on; "speed up" to a plane already at 250 knots asks "which aircraft?".

Waiting on the owner: Schiphol charts (on hold), testing on a real phone, Steam account and store page, starting the Windows and Mac apps once.

## Mistakes from this session, not to repeat

- A suggestion must stay on screen while the player says it. Pressing the microphone wiped the text and also the pending question, so "yes" never worked. The tests missed it because they skipped the button press: test the real button in a browser.
- Don't quietly carry out an incomplete ground instruction: let the crew ask for what is missing.
- Don't hide important things in a menu (the microphone).
- The OpenAI model `gpt-5-nano` is not available on this key (404); `gpt-5.4-nano` works. Keep the fallback list.
- Don't edit files while the full test suite runs in the same folder: use a separate worktree.

## Status of the AI pilots

**Not finished, not live.** A copy of the unfinished work is in the Squawk repo: `docs/wip/ai-pilots.patch`. It was made on commit e4c19e7; put it on the newest `main` with `git apply -3 docs/wip/ai-pilots.patch`. It does not pass the type check yet (`tests/smartIntent.test.ts` still uses the old names) and has not been tested. Finish it, delete the patch file, then push. If the patch file is gone, the work was finished: see the latest commits.

# Tasks — Unstuck Games

Decided work, in priority order. `[ ]` open · `[x]` done. Ideas that aren't decided live in
[`IDEAS.md`](IDEAS.md). Where things run: [`INFRA.md`](INFRA.md). The 19 Nov audit behind this
list: [`STATUS-2026-11-19.md`](STATUS-2026-11-19.md).

## Seren: open questions to settle, in this order (27 Nov)

From the campaign-length talk ([The Cow in the Road](https://claude.ai/artifact/GXX4pYsbtMdeGcw4Ve77UF)).
Jay: a campaign is **designed** for a length, never **set** to one; players wander off after the cow.
These come before more building, because later answers depend on them.

**1. The well (now).** Where the DM goes, **when the DM decides to**, usually because the player went
somewhere the campaign never wrote. It takes **the book and the campaign so far** (canon, open threads,
where the player is heading) and, where they exist, **the player's profile and moments** (the profile
steers which ideas suit them; the moments give it callbacks), and comes back with **a mini book**: ideas from the libraries (a place, its
people, a trouble, side quests, a villain move) woven together into one chapter that ties to what's
already true (Jay, 27 Nov). The weave engine, smaller. Not the Director: no seeds, no schedule.
- What goes in a mini book, how long it is, and how it ties back to open threads.
- The wait: a weave takes minutes, so the fortune teller narrates it, as she does the main book.
- The places library: towns, regions, roads as records. It's the one ingredient that doesn't exist yet.
- Canon write-back: what gets written to world state from every invention, and the well reading from it.
- Flavour by DM persona and by the player's style layer. (Replay comes from canon write-back, not seeds.)
- Fog: a rumour's truth stays on the server, the narrator gets one line, the same as campaign truths.

**2. How a campaign ends.** Nobody has said. Candidates: the spine resolves (and she offers another
hand), a front's clock fills (a failure ending), the character dies or retires, the player stops
coming back. And **what "book close" means without a set length**: the profile, the moments, the
chronicle and XP all write "at book close" (`seren/ADAPTIVE-DM.md`, the vault's write-at-completion rule).
Per arc? Per campaign? Both?
**Jay's shape (27 Nov), to discuss after the well and before villains:** the well is visited a **set
number of times**; after that, the campaign ends, and the player can **weave a new book for a new
campaign and take the same character** with them. That makes this really a question of **character
survivability**: what carries over between campaigns (level, gear, scars, companions, moments, the
profile), what resets, and how the ladder fits a seasoned character to a new campaign's level.

**3. Villain moves: the next major set of decisions.** 90 researched, scored, picker built
([The Villain Cut](https://claude.ai/artifact/KUajGQbVNezf3PGXiX6yA9)), cut not made. Re-score with the
one-evening assumption taken out of the brief before Jay vetoes.

**4. The NPC and antagonist libraries have never been evaluated.** The well leans on them: the 42 role
templates (`SEREN/npcs/tables/roles/`), the antagonist templates (`SEREN/npcs/antagonists/`), the
adventurers, and the builder tables (`seren/BUILDER-TABLES.md`). Same treatment as the other libraries?

**5. The eight length decisions** on the page above, Jay's picks pending: the designed length, what the
length dial measures (sessions or story time), the well, canon write-back, the well and the Director
kept apart, another hand when the spine is spent, multi-session restarts as the core test.

**6. Director pacing across sessions.** Do threads carry over or wait? The cold pile spans sessions.
Is the 7-turn floor counted across them?

**7. Docs to correct, no re-evaluation** (Jay: everything was reviewed by hand). "One evening" crept
into: the side-quest feasibility notes (Five Nights, the Villain's Old Nurse), the URGENT and adaptive-DM
rows in `IDEAS.md`, and the villain scoring brief.

## P0: Elsewhere back out (Roman asked to play)

- [x] **Reset Elsewhere's password**: 19 Nov, the one set on 16 Nov didn't open the door.
- [x] **Test Bedrock in a real Elsewhere turn**: 19 Nov, briefing narrated, order interpreted, watch sealed.
- [x] **Find the player's request**: 24 Nov. It came by Gmail on 15 Oct, before the move. The
      new box holds no contact messages.
- [x] **Mail in SA's account**: 24 Nov. It was already set up: the domain is verified with DKIM
      live, Jay's Gmail is verified, and sending is on. SES is still in sandbox, which is fine,
      because the contact form only ever sends to Jay.
- [x] **Set the budget**: 24 Nov. "Unstuck monthly", $25, alerts to Jay's Gmail. Jay confirms the
      AWS subscription email.
- [x] **The note to the player**: 24 Nov, Jay emailed Roman the password.
- [x] **`/play/` 404 fixed** (#157, 24 Nov): every PLAY button linked to `/play/`, and the
      server only answered `/play`.
- [x] **No play clock** (#158, 24 Nov): `ELSEWHERE_SESSION_MINUTES` defaults to 0. An open tab
      used to spend the 30 minutes. The AI caps (16 interpret, 14 narrate, 1 chronicle, 20¢) are
      the only limit now, and the pill reads "N OF 14 BRIEFINGS". The owner link skips the caps too.
- [x] **One panel, the turn as an accordion, bigger type** (#159, 24 Nov): live and checked in
      Chrome. Mockup: `elsewhere/mockups/layout-2026-11-24.html`.
- [ ] **Owner link**: set `ELSEWHERE_OWNER_TOKEN` (the command is in the 24 Nov session), open
      `/play?owner=…` once, and click New World. Unlimited only applies to worlds made after.
- [ ] **Jay plays a session himself** on the new layout.
- [ ] At 960px tall, the order step scrolls 72px inside the panel. It fits at 1120. Tighten it
      if it bothers anyone.

## P0: SEREN with the player's own Anthropic key

- [x] **Route and the three calls** (19 Nov, `DECISIONS.md`): web table · just this player ·
      Sonnet with Opus optional · a cap the player sets.
- [x] **Test Bedrock in a real SEREN turn**: 19 Nov, Nova Pro narrated, `/api/turn` returned 200.
- [x] **Built, merged and deployed** (#156, 24 Nov). `SEREN_BYOK` holds Jay's Gmail.
- [x] **Tested on prod with Jay's key**: 24 Nov. Opus narrated a turn, asked for a roll and
      resolved it, for 30¢ in total.
- [x] **Asked Andy for his Google email**: 24 Nov, in #andy-chats.
- [ ] **When Andy replies:** add his email to `SEREN_BYOK`, `SEREN_ALLOW` and the Google test
      users, then `seren-env` and `seren-start`.

## P1: After the move

- [ ] Re-send Bunny's new link (`box.ps1 bunny-links`).
- [ ] Retire the old account (P4 of `PLAN-SA-MOVE.md`): root sign-in → Troubleshoot MFA.
- [ ] Disable the old Google client secret once the old box is gone.
- [ ] Update the README's game list and the `INFRA.md` box table: it still names account
      `968053968391` and `18.225.22.191`, but the box is now `i-0d7871ef3ccb0364c` at `18.190.113.119`.
- [ ] Andy's 10 Nov messages in #andy-chats (couldn't pay at imprint.selfactual.ai/billing;
      unclear what to do after setup) look unanswered. That's SA, not UG; noted here so it isn't lost.

## P1: Seren 1.5 (scoped 24 Nov, CC-162)

Scope and every pick are in [`DECISIONS.md`](DECISIONS.md) (two 24 Nov entries). The vault super task is
SAI-1013. Pages: [launch](https://claude.ai/artifact/8DMghfTBSYgL6VXtLvJMWM) ·
[scope picker](https://claude.ai/artifact/CvXAmxKXvRrV1rR8aiusWd) ·
[additions](https://claude.ai/artifact/BGxKCy8jjgGsE3aXDnnePd) ·
[mischief](https://claude.ai/artifact/SfK3hUoUka2khhqeMAcPyF) ·
[side quests](https://claude.ai/artifact/Be3W7tTkgiSPPkjGnQsB4E) ·
[chronicle sample](https://claude.ai/artifact/554MdoTUMKSMEqaKuYdd8i) (private: licensed module).
Data, in the private SEREN-AI repo (moved off this public one 25 Nov): `libraries/mischief/pass-1.json`
(118), `libraries/sidequests/pass-1.json` (97). Published campaigns: `campaigns/published/` there too.

- [ ] **First: spec the game and the features** (Jay, 25 Nov: the MCP comes last, because it has to
      carry what the specs decide). Then a version roadmap and timeline. **Architecture settled 25 Nov**
      (A1–A8 in `DECISIONS.md`): one engine (the web port's Python), state only through code, the log
      is the record, the book fixed with play on top, the Director in code, fog fails closed, a server clock.
- [ ] **Last: plan how to build the MCP** rather than building the obvious one. Check Imprint (sessions,
      MCP v2), guard approvals, Judgement OS and MINDER before lifting from Campfire or QuestBook.
      Until then every platform and backend pick is a maybe.

**The order, from 27 Nov (Jay: "campaigns first, one at a time").** The site is done (`/next`, #162 and
#163). Work down this list; one campaign is finished before the next one starts.
- [x] **0. The five shared characters** (decided 27 Nov, `DECISIONS.md`): five who can walk into any
      campaign. Each gets a name, a class and who they are, plus SRD builds at level 3 and level 5, with no tie
      written in (the weave supplies the tie). They replace Blood and Ink's five placeholders.
      **Source:** 8–10 D&D Beyond sheets from Mike's campaign. Jay sends the links. CC reads each one in Chrome,
      and five are picked. Each is anonymised and Seren-ized: renamed, refocused onto SRD 5.2.1, and kept
      off min-maxed builds. Each gets its own Seren-style picker (yes / no / edit on every suggested change).
      **27 Nov:** six approved (see `DECISIONS.md`). Card art comes from GPT, saved in SEREN-AI at
      `characters/shared/art/`. **Art done 27 Nov:** all six portraits (the matched night-city set) and all six
      in situ, every one checked and kept (SEREN-AI `9a6b13b`). **Write-ups and builds done and rules-checked**
      (`characters/shared/shared-six.json`, `a7673fc`). The picker page is
      [Who You Play](https://claude.ai/artifact/QoqFWVcuzBCoWircKgj5qz). **Order decided:** campaign, character,
      fortune teller (see `DECISIONS.md`). **Built 27 Nov:** Who walks in? is in the table (`deal.html`, so
      on the web and in the Claude app), Blood and Ink's `pc` deck is gone (SEREN-AI `d7f2e0a`), and the
      MCP tests pass (`5555be2`). **Step 0 is done** apart from shipping, which goes with the 1.5 branch.
- [x] **1. Blood and Ink.** Tighten it. Its `pc` slot deals the shared five. Lift it out of `LIVE/` without
      Jay's sessions, add the SRD 5.2.1 attribution, and design the first dungeon under the press.
      **Done 27 Nov** from Jay's picks: "the ward", the five rooms under the press (SEREN-AI `8dce843`).
- [x] **2. Quire.** Today it's a card and art only. Write its deck (origins, companions, personas, 2–3
      antagonists), its truths, and its locked spine, then tighten it.
      **Done 27 Nov:** the heir, the Closed Stacks, a sealed dragon card; the charm-seller's secret kept off
      every face (with the parent card she's Imrith's go-between). Selectable (SEREN-AI `08090ba`…`4393f11`).
- [x] **3. Tallage.** The same as Quire. **Done 27 Nov:** the foundling, Fosk/Vey/Fenn, Dirk as a companion,
      Fosk ruined not killed, the cold-store. Selectable (SEREN-AI `43d1020`, `4393f11`). Not yet woven for
      real: the first game dealt from Quire or Tallage is its playtest. Name echoes to watch: Brann/Brannoc,
      Sylas Fennick/Fenn.
- [x] **4. A published campaign's truths reach the weaver**, so its mystery is its own and not invented on each weave.
- [x] **5. Score DM mischief** (118 tricks, unscored past heat), then cut the 1.5 subsets of mischief and
      side quests (97, scored). **Mischief done 27 Nov:** two blind scorers, Jay's cut (38 ship, 4 cruel off by
      default, 4 held for 1.6), and a feasibility pass: all 42 work, 11 adapted (SEREN-AI `ec4d529`, `a29eeba`).
      **Side quests done 27 Nov:** Jay's cut, 37 ship, feasibility 23 as-is and 14 adapted, none required
      (SEREN-AI `66479e6`, `8ac7731`).
- [ ] **6. Villain moves:** the library the site promises (about thirty in 1.5). It doesn't exist yet.
- [ ] **7. DM personas' allow and block lists** (five personas: Play Master, Rulemaker, Jester, Wick, Registrar).
- [ ] **8. Try the app in real Claude:** the custom connector, plus the first real full-book weave.
- [ ] **A DM who knows you** (decided 27 Nov, spec `seren/ADAPTIVE-DM.md`). **In 1.5:** player accounts,
      the Seren container in the vault (style, preferences, moments), moments and profile updates at book close,
      and her welcome to a new player ("what should I call you?", in the teller UI). The adaptive draw waits for
      the Director. Needs the vault principles reconciled, and the SA sections that may cross named.
- [ ] **Later in 1.5:** the shared card library (thousands of tropes, allow and block lists per
      campaign), the chronicle, fronts and clocks, the one engine (A1–A8), and the table-app rethink.

**The cut, decided 25 Nov** ([versions picker](https://claude.ai/artifact/3oy46G41rzYB3ZaP1SqifX); `DECISIONS.md`).

**Milestone one (Jay, 25 Nov): the first magic moment, in Claude via MCP.** Choose a campaign
(a summary card each: title, header graphic, key info, description, starting level, tags for what's
locked and how much chaos is allowed), then the deal, the dials, and the book presented.
Decided (`DECISIONS.md`, 25 Nov): all three originals shown on the shelf, blood-and-ink tightened
and decked; the weave unchanged except its inputs, on our server; campaigns set dial ranges; an
**MCP MVP plan first**: the smallest server with the 2–3 tools the app needs.
**The order (Jay, 26 Nov): local, then web, then the interactive app.** The real dream is the deal
(the three campaigns plus generate-your-own) and the book, downloadable as markdown.
- [ ] **1. Local:** the Seren site running on Jay's machine with fake AI (`SEREN_AI=mock`), the
      approved shelf-and-deal look at `/deal`, and the book with a markdown download. Click it all in Chrome.
- [x] **Then the campaigns:** tighten blood-and-ink, deck quire and tallage, felt in the local build. **Done 27 Nov:** all three selectable.
- [ ] **2. Web:** a new `seren.unstuck-games.com/next` that holds it, wired to the real weave.
- [ ] **3. The interactive app:** the whole flow working inside Claude off the MCP. **Built 26 Nov, on this
      laptop:** `seren/mcp/run-tunnel.ps1` (Cloudflare quick tunnel), `open_seren` + app-only `seren_deal` /
      `seren_weave` on the web port's engine, books saved for red team. **Not yet tried in real Claude:** Jay
      adds the printed address as a custom connector. The real weaver now writes the full book after the
      auditor (`weave.book`); **not yet run for real** (AWS sign-in had expired).
- [x] **Published campaigns' truths should reach the weaver** (DM-side), so a published campaign's mystery
      is its own rather than invented each weave. Today only sealed cards are added.
- [ ] **Build the MCP MVP** (step 3 above) per `seren/MCP-MVP-PLAN.md` (approved with edits 25 Nov): seven visible
      steps from the campaign format to the book saved and downloadable for red team.

**1.5**
- [ ] The one engine, A1–A8 built.
- [ ] Seren inside Claude (MCP), SAI-1014 · dice the model can't fudge · fog that fails closed.
- [ ] **The table app, rethought** (Jay: "a fun little thing to work on earlier than later"). We have one
      built; now that apps can talk to chat and back, and animate, it gets a serious rethink. Includes
      the map with fog and the rest of the table. Goes with the animated fortune teller in `IDEAS.md`.
      **Jay, 27 Nov:** this is the in-game table, not the fortune teller's deal, and it **must include the
      book**: the player's own book, always to hand as the reminder of the core facts (who they are,
      their people, how the place works, who's who, the places they know, tonight). **Merge the two
      tables:** Seren's (`seren/web/static/table.html`) and the bigger one built for Mike's campaign. Find
      which that is first (the Ser'en table sheet, `ug:seren-table`, or `table-sheet/`), then take the best
      features of each.
- [ ] **The Loom is now the Deal**, and preflight.py the Doorkeeper. Rename the code at build time:
      `loom.html`, `loom.ps1`, and the "weave" wording in the Seren skill and docs.
- [ ] The Director and the randomness engine, SAI-1017 · fronts and clocks (Dungeon World and Blades,
      both CC BY 3.0).
- [ ] DM mischief, SAI-1015, and the side-quest library: score both (SAI-1016), ship a subset.
- [ ] DM personas with their own allow/block lists. Local Seren already has four in `SEREN/dm/personas/`
      (The Play Master, the default; The Rulemaker; The Jester; Wick), so this adds the lists to them.
- [ ] **The existing start flow, moved into Claude as the app:** the table with the fortune teller deals
      the cards (some random, some player preferences), then the tuning dials, then the Doorkeeper and
      the door, then the campaign boots in Claude. Same flow as local Seren today, made sexy. (Replaces
      "session zero as a form", which was never a separate thing; settled 25 Nov.)
- [ ] **Publish the three originals** (blood-and-ink, quire, tallage): review and tighten each, write
      its decks (origins, companions, personas, 2–3 antagonists), lock its spine, and lift it out of
      `LIVE/` without Jay's played sessions. SRD 5.2.1 attribution copied from the PDF.
      **blood-and-ink is the starter**, with the first dungeon under the press.
- [ ] **Published campaigns at the table:** every card dealt face down on a card back made for that
      campaign (generated art), flipped one at a time. Each slot is dealt, locked (face
      up, in chains) or hidden (sealed until the story reveals it), set per campaign. The antagonist
      is normally shown. Dials always stay. Part of the table-app rethink.
- [ ] The campaign chronicle, SAI-1019.
- [ ] Turn any material into a campaign (corpus → campaign, SRN-17), SAI-1020.
- [ ] Squint inside Seren, SAI-589 (the trust model first). **Squint uses the campaign's deck**
      (Jay, 25 Nov): played at a campaign's table, it's dealt on that campaign's own card backs. The player
      always carries a Squint pack in their inventory, with the campaign's backs.

**1.6**
- [ ] Multiplayer, each player with their own Claude. Jay and Andy first, needs Andy's email;
      per-player fog (A7) and turn-waiting on the clock (A8) come with it.
- [ ] Towns, castles and cities (the instance ladder after the first dungeon).
- [ ] Any model as the DM.

**Later**
- [ ] The world moves while you're away (a player option; A8's clock is built in 1.5 regardless).
- [ ] Seeds as a backlog and an active list · red team's five QuestBook tests.

## P2: Later

- [ ] Decide whether SEREN and Elsewhere move from Nova to Claude on Bedrock (SA's quota allows it).
- [ ] SEREN own key for more players: today it's one email list (`SEREN_BYOK`). Decide the
      policy (guest list or paid) when there's a paid tier.

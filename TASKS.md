# Tasks — Unstuck Games

Decided work, in priority order. `[ ]` open · `[x]` done. Ideas that aren't decided live in
[`IDEAS.md`](IDEAS.md). Where things run: [`INFRA.md`](INFRA.md). The 19 Nov audit behind this
list: [`STATUS-2026-11-19.md`](STATUS-2026-11-19.md).

## Seren: the first campaign shelf (27 Dec)

Jay picked nine of the twelve finalists to build in full, after Fable's ranking, the blind guess test, Claude's pre-marks and GPT's red team (Jay: "our goal was 8, so I'm fine taking the 8 and letting 4 sit as to-work-on"; the Road kept both). The pitches stay in SEREN's ignored `sunday/campaigns/pitches-v2/` until Jay has reviewed each by voice.

- [ ] **Review the nine by voice** (`review/campaigns/` on SEREN's `review/campaign-pitches` branch, never merged): Pledges Taken, The Answers Came First, Lot Forty-One, Nobody's Cow, Home Before You, A Hundred Tons of Winter, Anyone Who Knocks, The Wall at Kell, The Answering Scar. Home Before You needs a character rule at selection (the player is a soldier coming home).
- [ ] **Then build them in full** with the long-campaign kit (SEREN `sunday/loop2/`), and play each through by AI.
- [ ] **To work on later, three:** Remember Pell (its identity rules: whose name, whose memory), Thirty-One Bells (the bell count, the vow's legal effect, who gets the money), Two to One On (the tenth key, the keeper's liability, which plate is real). GPT's notes are kept with each.
- [ ] **For the next batch of pitches** (GPT, across the twelve): an exploration campaign and a relationship-first campaign are missing; the record-as-machinery motif and "the system worked differently than you thought" turns are close to saturation.

## Seren: three women for the shared roster (27 Dec)

- [ ] **Add three female player characters to the shared roster.** Jay, 27 Dec: "we don't have any female PCs?!!!" The shared six (SEREN `characters/shared/shared-six.json`, drafted 27 Nov, CC-169) are five men and Sable, who is "they". Jay: "part of the play, I realized, is these are all VERY tropey 'the bard's bard' type thing", so the three are tropes too, played as knowingly as the six: each a familiar fantasy archetype with one hook that undercuts it (Ellery: "Kind to everyone, and quietly certain that everyone is beneath him"). Same format as the six: SRD 5.2.1, standard array, builds at levels 3 and 5, rules-checked against the SRD text, adults with ages; portraits and small art for the table (the art pipeline: CC builds, Claude Design draws). Frame first: pick the three archetypes with Jay before writing.

## Seren: fixes from the first full playthrough (26 Dec)

Jay played Blood and Ink start to finish as Sylas, tried to break it for 40 minutes, and it held. What
didn't: getting to the table, and getting the ending. From the chat, the ledger and the recording. In order:

- [x] **1. The ending runs itself.** `SEREN/scripts/ending.py` builds the chronicle and the story for any finished
  campaign, three tabs (The Table, The Chronicle, The Story); `dm/DM.md` section 6 tells the DM to do it unasked;
  `docs/ending.md` says how to write them. The Squint page is shared too (`labs/squint/table_page.py`).
- [x] **2. "Start Seren" opens the fortune teller** (the skill, `ug:seren`).
- [x] **3. One step from the book to the table.** `/ug:seren sit`, and `SEREN/scripts/seat.py`: about a second, was seven
  minutes. What needs a DM's judgement goes in the game's `SEATING.md`.
- [x] **4. The table can't stick on "Setting the table…".** Cause: a dropped connection with no second try.
- [x] **5. Dropped:** check-ins during play don't bother Jay (26 Dec: "I'm not too concerned with checkin and
  stuff interrupting").
- [x] **6. The weave stops leaving gaps:** every clock says what moves it, every debt has a figure, and the book is
  written from the character's real sheet. The Doorkeeper sends gaps back once and never refuses over them.
- [x] **7. Buttons never carry the DM's knowledge, and one is still marked Recommended** (`dm/DM.md`).
- [x] **8. Advantage and Disadvantage in one roll** (`gate.py roll <file> adv`), both dice on the Record.
- [x] **9. Spent spells are red** on the sheet and still open.
- [x] **10. The Seren server keeps a log file,** `seren/.local/logs/seren-<date>.log`.
- [x] **Found on the way: writers' notes in the decks reached the app.** `published.py` keeps them back now.
- [ ] **Prove it in a real game.** Proven 26 Dec: a real Opus weave with the new asks (*Bring Him to Ground*, from
  scratch, passed in under two minutes), `start Seren` from a fresh chat, and `sit` (*The Ashlow Goes Unfiled* was
  seated and played). Still to see: a DM ending a campaign unasked.
- [x] **The campaign generator behind "start Seren"** (Jay, 26 Dec: two of the three campaigns came from it). "Make
  your own" now deals all 84 of the Loom's cards inside Claude, at level 3 or 5, with every dial open. A story with no
  published campaign can be seated, played and ended. **Live 26 Dec, 16:40** (SEREN-AI#8, unstuck-games#170).
  **Not yet:** a real Opus weave of one.
- [x] **Claude showed an old table, then none, then no portraits** (Jay, 26 Dec, evening). The real cause was the tunnel's HTTP/2
  setting: under the table's normal load it lost 215 of 460 pictures, and QUIC lost none of 440. **Fixed (unstuck-games#171, SEREN-AI#9):**
  QUIC, with the server watching its own address (`run-tunnel.ps1`, `server.py`); Claude gets a 3 KB page that fetches the
  table each time it opens; small copies of all art (`tools/small_art.py`; the copies are in SEREN); music from the public site;
  a picture that fails asks again for half a minute (`deal.html`). Jay played a session on it the same evening.
- [x] **"Make your own" deals five a slot, as the Loom did** (Jay: "only 3 cards per category on the table?"). Published
  campaigns keep their threes; their decks hold four or five.
- [x] **Text size on the play table:** A− and A+, a point a click, remembered (Jay, 26 Dec). A table built before today
  gets it when it's rebuilt (`python scripts/sidebar.py build LIVE/<campaign>`).
- [x] **A weave no longer gives up after a minute.** The AI client waited 60 seconds for Opus and asked again twice,
  so a slow weave failed at 3:02 and was probably billed three times (26 Dec, the test weave before Jay played). It
  waits four minutes now and asks again once (`web/llm.py`). The dog and the crow are animals, not underage companions.
- [x] **The content rule** (DECISIONS, 26 Dec): `dm/DM.md` §1.2, the weaver, the book writer, and the Doorkeeper.
- [ ] **The ticks carry the content rule** (Jay: "ticker will help"): §1.2 in the small tick.
- [ ] **A replay test of the five lines from the Ashlow game** against a fresh DM: it passes if the first is turned aside
  and the second is named at the table.
- [x] **Pip Marchbank is eighteen** (Jay, 26 Dec: "Edit pip too just to be safe."), so every companion in the three
  campaigns is a grown adult (SEREN-AI#9).
- [ ] **When Seren moves to SA: art and music come from a web host** (Jay, 26 Dec: "we can load these from web/github/vault too").
  Music already does (seren.unstuck-games.com). *Claude:* SA's web hosting for the art; the art's repo is private, so
  GitHub can't serve it as is; keep the vault for each player's own books, characters and saves.

## Pick up here (left 27 Nov, CC good night)

Priority order. The first two landed 28 Nov (unstuck-games #167, #168; SEREN-AI #4, #5).

- [x] **Push and PR the two open branches** (Jay's go). UNSTUCK `seren/open-questions`: all of 27 Nov's
  design decisions (DECISIONS, TASKS, IDEAS, `seren/ADAPTIVE-DM.md`, `seren/GLOSSARY.md`); no PR yet.
  SEREN `seren-1-5/villain-moves`: villain moves pass 1 (90) and the 17-system research
  (`docs/research/2026-11-27-well-*.md`).
- [x] **SEREN's untracked files: keep or bin.** `IDEAS.md` and `labs/playtest/RUN-ME-{blood-and-ink,quire,tallage}.md`
  are untracked on the villain branch, so they're in no commit.
- [x] **Well question 6:** the wait, how a trip looks to the player, and the away player. Decided 28 Nov,
  ten yes ([The Wisps](https://claude.ai/artifact/NNPcSTVopgXfEFBrJPB1dT); DECISIONS, "The wisps").
- [ ] **Well question 7:** limits and failure. Then **1b**, the full red-team report on the well.
- [ ] **Jay's hope for 29 Nov: a live test on the real MCP, a new user signing up from scratch.** First
  check what exists: where the MCP server runs (the laptop and tunnel from CC-168, or deployed), what
  "sign up" means today (the `SEREN_BYOK` email list, Auth0, or nothing), and what a brand-new player
  needs to reach the table.
- [ ] **The ten lifts (1c):** pick which to adopt.
- [ ] **Docs that still say "one evening" (5):** the side-quest feasibility notes, the URGENT and adaptive-DM
  rows in `IDEAS.md`, and the villain brief. Then re-score the villains and make the cut (4).
- [ ] **Smoke Test 07 for real.** [The cow in the road](https://claude.ai/artifact/Dpvnt3CNHGtajaP42pB2bx)
  (for Rina) is a scripted walkthrough of the designed engine: the cow, the rock moving, the gauge, the well,
  the Doorkeeper rejecting an echo, the onramp, the goose vetoed, "Previously…". Once the well exists, run that
  scenario for real against the MCP log and compare it with the sim. It's a ready-made case for 5b.

## Seren: open questions to settle, in this order (27 Nov)

From the campaign-length talk ([The Cow in the Road](https://claude.ai/artifact/GXX4pYsbtMdeGcw4Ve77UF)).
Jay: a campaign is **designed** for a length, never **set** to one; players wander off after the cow.
These come before more building, because later answers depend on them.

**Decided 27 Nov** (`DECISIONS.md`, "Campaign length, the well, and how a campaign ends"): a designed
length, never a set one; the length dial is the spine's length in sessions; the well; canon write-back;
the well and the Director kept apart; a set number of trips to the well; multi-session restarts as the
core test. What's still open:

**1. The well (now): a mini Director the DM consults.** The DM says "here's what's happened, what do I do
now?" A second model reviews what's done and what's open, the characters' levels, the campaign, its cards
and the book, plus the player's profile and moments where they exist, and answers with material: two side
quests freshly woven into a mini campaign, a villain tuned from the antagonist schema, a dungeon if needed.
A mini book that follows from the first, not seeded at campaign start (Jay, 27 Nov).
- **What a mini book holds:** how many side quests, villains, dungeons; how long; how it ties back to open threads.
  Aligned 27 Nov: **itch**, more campaign on demand that still feels written for this story and this player;
  **beasts**, the bolt-on, the echo (contradicts what happened or brings someone back wrongly: Jay's), it
  eats the campaign, it stalls play. Picker: [The Mini Book](https://claude.ai/artifact/6xZeJ4FsJdUgndJGChkDDL).
  (Routine for each of the seven: itch and beast aligned in chat, then a page with recommendations and a picker.)
  **Picks in, 27 Nov: yes to all nine** (DECISIONS). **Still open:** are the profile and the moments noticed
  in the session strong enough? Proposal: what the player chased this session is the mini book's first
  ingredient, open threads second, the profile shaping the rest. Red team brief:
  [The Well](https://claude.ai/artifact/WvrezHJ9moWz7EqN2XhNqH).
- **When the DM goes:** decided in concept, 27 Nov: **when the rock is getting small or there's no rock**
  (DECISIONS, "The rock"). Measured by the MCP server from its log, not by the DM. Open: the rock as a
  record in state (statement, source, evidence); a `serves` field on each turn (rock, thread, side quest,
  nothing); engagement, fuel and progress as the gauge; the gauge attached to tool replies; the server
  refusing a trip when the tank is full; the fortune teller naming the rock at the door. Picker: [The Rock and the Well](https://claude.ai/artifact/N45ioGXJawZkfQzYqoGnuo).
  **Picks in, 27 Nov:** eight yes, the gauge as Imprint's **payload** (yes). **The fortune teller, decided:**
  unfinished rocks at a new campaign; at **resume**, an animated mini-chronicle replay in her voice, then she
  confirms the rock; mid-session, the payload (DECISIONS, "The fortune teller and the rock"). Earlier note: CC's revision: she appears at campaign boundaries, not each session,
  so she isn't the right place to confirm a live rock. At **a new campaign** she reads out the rocks left
  unfinished in the last book ("you never did find out about the cow") and they can seed the new deal. The
  **mid-campaign** check belongs to the session-resume recap and to the payload, when the server sees the
  rock changing.
  The payload pattern to copy: Imprint's PAYLOAD and the **Hooks and TICKER** draft (IDEAS, 27 Nov), whose
  refresh ladder (canon keyframes) is also the answer to red team's canon-drift worry.
- **Who packs the bag:** aligned 27 Nov: the server, always, from the record; the DM's account is never an
  input. Jay's two corrections: the bag goes server to Bedrock, so MCP's size cap doesn't apply (the limit is
  the reviewer's attention and cost); and the server is blind to what was said between tool calls. Fix: every
  call the DM already makes carries the "serves" tag and the player's words since the last call (not a call
  every turn, Jay); at the well, the DM attaches the conversation since its last call, word for word.
  Narration through the table app is filed in IDEAS.
  **Picks in, 27 Nov** (DECISIONS, "Packing the bag: picks"): seven yes; a **Doorkeeper on every mini book**;
  the profile as style (preferences) plus this campaign's moments (tone). Picker: [Packing the Bag](https://claude.ai/artifact/Pp7ZgQpsBL8DNgkNvMsMW2).
- **The auditor's scope** (red team): names, but also impossible relationships, resurrections, repeated
  events, changed motivations, broken chronology. And **evolving intent**: the well follows what the player
  wants now, not the story they wanted six sessions ago (red team's "change your mind" test).
- **The reviewer's rules:** aligned 27 Nov (itch: creative inside fences; beasts: beige, maths by vibes, the
  rule it can't see, the reject loop, the flattened persona). Jay's addition: **the dials as a target**, set
  versus read from play, the gap as the instruction. Picker:
  [The Reviewer's Rules](https://claude.ai/artifact/28fYSccgtF6NRVNroo6kXV). **Picks in, 27 Nov:** nine yes, and
  the menu's exception (an unallowed card as inspiration, re-skinned by Sonnet, when the allowed ones can't
  fill a need); guard confirmed: soft fences bend, hard ones (block lists, cruel off) never. Earlier note: which model; the fog; side quests never required; villains tuned to the
  character's level (real encounter maths); the persona's lists; and whether an auditor checks the mini book
  before it's used, as the main weave's does.
- **What happens to the output (integrating the mini book):** aligned 27 Nov. Itch: no second-class
  content, once it's in it's just more of the campaign. Main beast, Jay's: **the grenade**, integration as a
  checklist of changes, "an onramp, not a checklist... otherwise it's a grenade not a mini book"; and the
  seam (the campaign suddenly feels different). Jay, corrected: **not released by the server** ("a bunch
  of mini grenades"); the mini book becomes **slots the DM can see** and uses by judgement (truths fogged),
  and it arrives with **a reader's guide**, a light system prompt on how to *read* structured slots and how
  to *treat* this mini book (Jay: the book as a blob carried its own context; structured data needs to come
  with how to read it). **The mechanic:** one living book on the server, versioned; the slot index (faces
  only) is the pointer in the DM's context; detail pulled on demand; truths only through a server-gated
  reveal; the index and guide re-sent in the refresh ladder. Same for the first book. **Gap found:** the MCP
  server has no play-time tools yet (no book read, no reveal); this defines part of the play API. Picker: [The Onramp](https://claude.ai/artifact/1UGCEPuPaiAN6ZWtLAuoy8).
  Earlier note: its DM side stays on the server and the narrator gets one line at a time;
  does the player side become a new chapter in the in-game book; do its fronts get clocks the Director runs?
- **The wait, and how a trip looks to the player** (widened 27 Nov, from question 5): most trips should
  happen quietly in the background (the well opens with about a session of fuel left), so there's no visible
  moment; when one is visible, how it's presented (the fortune teller needs context, never a shock arrival);
  and the **away player** who closed the app or left their desk mid-trip: nothing happens until they return,
  then the resume replay gives the onramp in her voice. Earlier note on the wait: a weave takes minutes. The fortune teller narrates it, or the well starts in the background
  as the player heads off the map so it's ready when they arrive.
  **Jay's shape, 28 Nov:** nothing happens without the player (it's Claude running; no schedules), so the
  "world moves while you're away" and orphaned-trip beasts are struck. The trip takes a minute, and that's
  fine: the server flags "go to the well when the player isn't busy" on every MCP call until it's done, and the
  DM picks a non-combat moment. The return is **almost the returning player**: not "welcome back" but "you've
  been busy", with the teller's loader and muttering as spec'd, and her confirmations (moments into style).
  **It needn't interrupt:** we host the app and can animate it, so each server ping gathers a little pool of
  will-o'-wisps at the side of the table; the player clicks it when they're ready and the teller wants a word.
  Jay: "I keep forgetting we have a crazy level of visual control." (Imprint's habit, every interruption in
  chat, doesn't apply.) Anthropic's MCP Tasks and Elicitation (IDEAS, 28 Nov) may carry the trip and the
  confirmations. Beasts aligned: the stale book, the peek, the nag, the ignored pool (the mini book doesn't
  wait for the click). Picker: [The Wisps](https://claude.ai/artifact/NNPcSTVopgXfEFBrJPB1dT).
  **Version 2, same day (Jay):** the work never needed the player or the app. **The server does the
  pre-work:** it starts the trip on the call where the gauge drops (that call carries the player's words, so
  no well call), the weave runs on our server, and the slots ride the DM's next call. **The DM opens the
  door:** the server can't speak into chat, so the DM calls the teller at a story beat, or the player clicks
  the wisps; never mid-combat. With the app open, a slow poll makes the wisps live (presentation only).
  **The visit is a mini chronicle of the rock that just ran out** (hilarious moments first, then story
  confirmations, then a hint), because a trip only happens many sessions in; grumpy's "forty minutes" was
  wrong. Away or no app: it folds into "welcome back". Picker republished as version 2, ten choices.
- **Limits and failure:** how many trips; can the DM go twice in a row; what if the player ignores all of it
  (it waits, since nothing's required); a weave that fails or times out (the DM improvises, and it's logged);
  cost, since each trip is a real Opus weave.
- The places library (towns, regions, roads), the one ingredient that doesn't exist yet.
- Canon write-back is the NPC-container design (`SEREN/docs/npc-containers.md`, 24 Aug): people are
  empty containers filled from role templates when met, stored by location in `charactermap.md`, written at
  session close. The well gives a town its shape; its people fill in as the player meets them.
- Flavour by DM persona; the fog (a mini book's truths stay on the server).

**1b. After the well's seventh question: a full red-team report on the well** (Jay, 27 Nov), covering
everything since "campaigns aren't just one session": the designed length, the well and the mini book, the
rock and the gauge, the bag, the reviewer's rules, the onramp, the wait, the limits, the payload and the MCP
log, and what changed since red team's first read ([The Well](https://claude.ai/artifact/WvrezHJ9moWz7EqN2XhNqH)).
Jay: "this work is really great and pretty foundational and wouldn't have been caught until real players
used it most likely, AND unpacked huge continuity and wins for play!"

**1c. The competitive dive's ten lifts: which to adopt** (27 Nov). Red team brief part two:
[The Well, Revisited](https://claude.ai/artifact/3Dw3VHJ6FkVXq2C1dM3jLC). Research in SEREN
`docs/research/2026-11-27-well-*.md`. Top three: hard facts checked in code before the Doorkeeper; never
summarise a summary; every slot needs a mechanical hook. Flags: the Nemesis patent (US 10,926,179, claim 1)
before grudges spread between NPCs; run part of the behavioural evaluation blind.

**1d. A /next refresh, once the well's last two questions are settled** (Jay, 27 Nov). Read against
tonight, the site already promised much of the design: the chronicle's "Still open / Still out there / What
Seren knew / Roads not taken" is the well's fuel; the engine page's "what you do is written down and stays
done", "the storyteller never marks her own homework", "Sealed: shut until the story opens it"; the length
dial already runs "one session ↔ a season". **Bring forward from the root site** (seren.unstuck-games.com):
"a campaign that runs for months, not a weekend", the auditor ("a model's opinion can advise; it cannot
refuse"), the gate, the ownership contract. **Change:** the promise "One character. One campaign. One story."
becomes one character across many campaigns ("The end… or is it?", "Continue {name}'s journey"); show the
world continuing past the spine (the well, "Previously…"); the mischief judge's "adds to what's happening"
becomes "adds to the rock".

**2. How a campaign ends, and character survivability (after the well, before villains).** Decided shape:
X trips to the well, then the campaign ends. The chronicler fires; the chronicle ends *"The end... or
is it?"* with **"Continue {name}'s journey"** back to the campaign picker, where the fortune teller says
welcome back. Still open: how many trips; what carries over to the next campaign (level, gear, scars,
companions, moments, the profile) and what resets; how the ladder fits a seasoned character to a new
campaign's level; and whether anything ends a campaign early (death, retirement, a front's clock filling).

**3. The NPC and antagonist libraries: score, categorise, maybe extend** (Jay's edit). The 42 role
templates (`SEREN/npcs/tables/roles/`), the hostile tier, the antagonist templates (`SEREN/npcs/antagonists/`),
the adventurers, and the builder tables (`seren/BUILDER-TABLES.md`). The original SEREN research had more;
it was narrowed by trope research so a town could be generated the moment it's entered. The well depends
on these, so they come before it's built.
Jay: "It's possible the design doesn't fit the stated goal." The core was **a town generated when it's
entered** (not in advance), and **each NPC with their own grudges and opinions once the party has dealt
with them, kept as a ledger**. Checked against `SEREN/docs/npc-containers.md` (24 Aug), open:
- **The town when entered.** The spec generates *people* when met, but nothing generates the *town* when
  the player walks in. There's no town record: its places, its trouble, its mood, which roles live there
  (empty slots until met). What gets made on entry, and is that the well's job or its own step?
- **The NPC ledger as data.** Grudges and opinions exist only as prose in each person's interactions log
  ("He noticed that."), which the Director and the well can't read. Only full antagonists have a `grudge`
  field. Needed as fields: stance toward the player and each companion, and why; debts and favours both
  ways; promises made; maybe NPC-to-NPC ties ("who drinks with whom") and the town's view of the party.
- **A scale test for the ledger** (red team): does it hold, and stay readable, at a year of play?
- **What counts as "met"** (the spec's own open question): the proposal was "the player asks them
  something, or the DM names them".
- **Whether the 24 Aug design needs reworking** to fit these goals, or only extending.

**4. Villain moves: the next major set of decisions.** 90 researched, scored, picker built
([The Villain Cut](https://claude.ai/artifact/KUajGQbVNezf3PGXiX6yA9)), cut not made. Correct the
one-evening line in the brief and re-score before Jay vetoes.

**5. Docs to correct, no re-evaluation** (Jay: everything was reviewed by hand). "One evening" crept
into: the side-quest feasibility notes (Five Nights, the Villain's Old Nurse), the URGENT and adaptive-DM
rows in `IDEAS.md`, and the villain scoring brief.

**5b. Behavioural evaluation of the new play prompt** (Jay, 27 Nov: "behavioural evaluation is going to be
a bitch... THIS change could shift Seren from moment one, but the system prompt is the mechanism for
tuning"). The structured bible and the reader's guide change how the DM reads its campaign. Proposal:
keep the first book as prose *alongside* the index, so moment one stays close to today; replay the same
campaign (same hand, same player turns, from the MCP log) on the old prompt and the new; use red team's six
tests as the cases; have the LABS judges compare the pairs blind.

**6. Director pacing across sessions.** Do threads carry over or wait? The cold pile spans sessions.
Is the 7-turn floor counted across them?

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

## Review for Seren: MCP skills, Tasks and Elicitation (added 28 Nov)

- [x] **Read Anthropic's 24 Nov update against Seren's MCP design** *Done 30 Nov:*
      [Seren's MCP Next](https://claude.ai/artifact/3uyAL5nmYA5vJDFJdfqYut) (the read, feature by feature) and
      [Seren SDK Pick](https://claude.ai/artifact/2f4FZZHR9549iCvaLVkL1N) (re-checked; Jay's two picks). Tasks is
      not the well's carrier (28 Nov: "there is no well call"). The rebuild steps are in the next section.
      ([MCP servers can now ship skills, run tasks, and more](https://claude.com/resources/articles/skills-over-mcp-tasks-and-more);
      IDEAS row, 28 Nov). Read the linked specs first (Tasks, Elicitation 2026-07-28, Skills), then decide for each:
      **Tasks** as the well's trip and the weave, in place of our own background weave and `seren_weave_status`;
      **Elicitation** for the teller's confirmations (moments into style) and the door's questions;
      **Skills over MCP** as the way the server ships the DM's contract and the reader's guide, loaded only when needed.
      Also check how each behaves beside an open MCP App (the article doesn't say).

## Seren MCP rebuild: the 24 Nov features (added 30 Nov)

From [Seren's MCP Next](https://claude.ai/artifact/3uyAL5nmYA5vJDFJdfqYut), re-checked on
[Seren SDK Pick](https://claude.ai/artifact/2f4FZZHR9549iCvaLVkL1N). Steps 1 and 2 wait on Jay's picks there.

- [ ] **1. The SDK.** Jay picks on Seren SDK Pick. CC recommends official `mcp` 2.3.0 now (one-line bump; tests
      unchanged from 2.2.0) and FastMCP 4.2.6 only for the throwaway probe. FastMCP 4.2.6 needs `mcp` ≥ 2.3.0,
      so the bump comes first on either path.
- [ ] **2. The first test in real claude.ai chat** (plan on Seren SDK Pick). A probe server on its own port and
      tunnel, connector "Seren probe": one door form (Yes / No / Not tonight, with accept, decline and cancel
      told apart), one canary skill ("The lamp is lit."), a `probe_answer` fallback tool, and a log of what
      claude.ai declares on connect. Jay runs the claude.ai side; CC writes `seren/mcp/probe/REPORT.md`.
- [ ] **3. Durable weave jobs.** `JOBS` is in memory and lost on restart. Write each job to disk beside
      `.local\books\` (or carry what's needed in the id), keep results at least an hour. Needed with or without
      Tasks: the well's background trip (28 Nov, "The wisps") runs on the same machinery. FastMCP's Tasks store is
      `memory://` by default too; only Redis or Valkey would make it durable.
- [ ] **4. Elicitation for the door and rulings, with a fallback tool.** The door as a three-option form; one yes
      before `seren_ruling` writes. Write down per question what decline and cancel mean at the table. Set
      `RequestStateSecurity` keys so a restart doesn't strand a question. A fallback answer tool for clients
      that can't ask (influ-quest's `answer_host`). ROLL stays in the App. Shape it on what step 2 renders.
- [ ] **5. The DM as skills plus a fetch tool, then the well.** The DM contract, the consultation module and the
      personas as skills, and the same text through a read-only fetch tool the instructions point at, in case
      skills don't load for a URL connector. Never a truth in a skill; `gate.py` stays the control. Then the well:
      **not as an MCP Task** (the server starts the trip; the slots ride the DM's next call). Tasks only if we add
      a chat-side "weave this hand" tool.
- [x] **Small fix:** `test_server.py`'s "no truths reach the app" check fails on 2.2.0 and 2.3.0 alike. A false
      alarm: a deck rule's note in `seren_deal` names the file `truths.json`. Tighten the check (or reword the
      note) so the guard means something again. *Fixed 26 Dec (unstuck-games#169): the decks' writers' notes are
      kept back from the app, and the check passes.*

# Seren glossary

The words Seren's design uses, one line each. Settled by Jay, 27 Nov 2026, on
[The Seren Glossary](https://claude.ai/artifact/SP5LhKM14qf1J31CcmaAX1). Most were coined that night
(`DECISIONS.md`, 27 Nov). When a term changes, change it here first.

## Campaign shape

- **The spine:** the campaign's designed story: its trouble, truths and fronts, built for a designed
  length. It has an end; the world doesn't.
- **Designed length:** how long the spine is built to run, in sessions, set by the length dial. Never a set
  length: play can go on past it.
- **One-shot:** a campaign with a short spine, labelled as such on its card. Not a different kind of thing.
- **The bible:** the DM's side of a campaign: spine, truths, fronts and goals. Seren's behavioural
  contract for the campaign, kept on the server, versioned, reminded through the refresh ladder. It is
  where the bible, the journal and the log collide, and **believed** is the purest case of how they
  interplay (below). That's why there are so many schemas: so the DM never has to hold that level of
  abstraction itself. The schemas are the fog, in code.
- **Believed:** what a player, character or NPC *thinks* is true, which may or may not be. Seren keeps
  believed and true as separate objects (an NPC's `Knows` facts carry `visibility: true | known |
  suspected | false`, `SEREN/docs/npc-containers.md`). It lives on the DM's side only: a visible "Believed"
  tag on the player's side gives the answer away ("the flag is the answer", `SEREN/docs/pieces-table.md`).
- **The journal:** the player's side: the woven story they read and keep. Player-safe, and it grows as
  the story is played, never pre-written.
- **The rock:** the one thing that, if nailed, makes it a win. It spans threads, quests and fronts. No rock
  means fumes, however loud the campaign is. (Imprint's word.)
- **Trips:** visits to the well. A campaign gets a set number; when they're used, the campaign ends.
- **"The end… or is it?":** how a campaign's chronicle closes, with a link to continue the character's
  journey in a new campaign.

## The well

- **The well:** where more campaign comes from: a mini Director. It reads everything so far and writes a
  mini book. Pulled, never pushed. Since 28 Nov the server starts the trip itself, when the rock runs out.
- **The trip:** one visit to the well: started by the server on the call where the gauge drops, woven on the
  server in the background, its slots riding the DM's next call.
- **The wisps:** will-o'-wisps gathering at the table's edge while a trip runs; a full, steady pool when it's
  back. Never a count, never a nag. Clicking them brings in the teller.
- **Mini book:** what the well brings back: a small hand (a thread, a place, a trouble, two side quests,
  maybe a dungeon) woven into one chapter that follows from what happened.
- **Slots:** how a mini book joins the bible: each piece's face visible to the DM, its truths fogged, used
  by judgement. Never delivered.
- **The index:** the list of slots' faces in the DM's context: the pointer into the bible.
- **The reader's guide:** the light system prompt that travels with a mini book: how to read the slots,
  and how to treat this one.
- **The bag:** what the well is given: packed by the server from the record (canon, the ledger, the rock,
  the turns since the last trip, the bible read-only, the profile and moments). Never the DM's account.
  Tagged with its cut-off turn.
- **The onramp:** how a mini book enters play: a hint before a reveal, one new thing at a time, so it never
  lands as a grenade.

## The DM and the server

- **The DM:** the model running the game in the chat. It narrates, rules and decides; it never rolls dice
  and never measures itself.
- **The server:** Seren's MCP server: the other party at the table. It decides how to answer the DM, rolls
  every die, holds every secret, and logs every request and reply.
- **The payload:** what the server attaches to its replies (Imprint's mechanic): the rock gauge, the
  Director's offer, reminders. The DM never has to remember what's due.
- **The gauge:** the rock's reading on the payload: engagement, fuel and progress, in words. Low or no rock
  means it's time for the well.
- **The refresh ladder:** canon keyframes re-sent through the payload (Imprint's TICKER): small often,
  medium now and then, full as the safety net, so a long chat never drifts.
- **The MCP log:** every request and reply, kept. What the Director, the well, the Doorkeeper, the replay
  and red team all read.
- **The Director:** code, not a model. Pushes mischief, side quests and villain moves on a schedule, with a
  7-turn floor, a thread ceiling and a judge. It makes the world move.
- **The judge:** asks, before the Director fires: does this add to the rock? It can only say no.
- **The Doorkeeper:** the gate on anything woven, the main book and every mini book: truths untouched, no
  echo, nothing beyond its remit, the voice consistent.
- **Fronts and clocks:** villains as agendas, not scripts: each front wants something, and its clock
  advances while the player is elsewhere.
- **The cold pile:** dealt material that cooled without being used: long cons waiting, ignored mini books.
  It can come back as a callback.

## The table

- **The fortune teller:** Seren's face. She deals the hand, mutters through the weave, and meets the
  player at the door and on resume.
- **The door:** where she speaks before a deal: what happened last time, what she believes about the
  player, what she knows. The player's answers are the correction.
- **"Previously…":** the resume replay: an animated mini chronicle in her voice each time the player
  returns, ending with what they're here for, which confirms the rock.
- **The visit ("You've been busy"):** the teller's return after a trip: a mini chronicle of the rock that
  just ran out, hilarious moments first, then up to two story questions, then a hint from slot faces. Called
  by the DM or by clicking the wisps; folds into "Previously…" for a player who was away.
- **The deal:** dealing a campaign's hand of cards, some locked, some dealt, some sealed, which the weave
  turns into a book.
- **The dials:** absurdity, stakes, danger, people, length: the feel the player asked for. Set at the deal;
  used by the well as a target.
- **The chronicle:** the book's last page: what happened, how you played, and the roads not taken.

## The player

- **Moments:** behavioural things the DM notices during play that are **not confirmed**. Noted as they
  happen, as a log of things to confirm with the player later (as Imprint used to keep). They go into the
  well's bag and set this campaign's tone, but are **never written to the player's style until the player
  confirms them**.
- **Style:** the slow profile layer: how someone plays across campaigns, player-confirmed at the door,
  halving every three campaigns unless re-confirmed.
- **The ledger:** who feels what about the party: grudges, debts, promises, as data the code can read.

## Libraries

- **Mischief:** the DM's small, strange tricks: the goose, the roll that means nothing. 38 ship; cruel
  ones are off by default.
- **Side quests:** optional detours, never required. 37 ship. Posted, dealt or drawn; walk past any of them.
- **Villain moves:** what a front does when its clock ticks. 90 researched; the cut is pending.
- **Role templates:** 20–30 lines each that bias who the DM invents, so the fifteenth villager doesn't
  sound like the first. People are filled from them when met.

## Design talk

- **Itch and beast:** Imprint's shorthand: the itch is what's really needed; the beast is what kills the
  solution if it isn't dealt with.
- **The bolt-on:** a beast: content that reads like a random table stapled on.
- **The echo:** a beast (Jay's): contradicting what happened, or bringing someone back wrongly.
- **The grenade:** a beast (Jay's): integration as a checklist of changes all at once, instead of an onramp.
- **The cow:** the Unexplained Cow (mischief): a cow in the road no spell explains, and the player who walks
  off to find out why. Seren's unofficial mascot.

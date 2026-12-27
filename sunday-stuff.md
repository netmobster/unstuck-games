# Sunday stuff · 27 Dec

Jay's list, in the order I'd do it. Every item ends in a pick. The tokens expire tonight, so the
big unattended runs go first, while we talk through the rest.

**Running now:** the SRD gear pages (weapons, armour, tools, gear). An agent is extracting them
the same way the spells were done. It reports back when done.

---

## Frame first (Jay, 27 Dec)

> "we probably need to define the categories first and the scoring for each ... OTHERWISE it's
> just writing into the void."

So every job runs in rounds, the way the mischief library was made:

1. **Round 1, the frame (running now).** For campaigns, the 15 to 20 hour format, items and
   scrolls, and the Loom decks: an agent scouts what we have and what other games do, another
   proposes three genuinely different frames, another tries to kill them, and the last turns
   the survivors into a picker. **You pick** the categories, axes and goals.
2. **Round 2, make and score.** Generate inside your frame, two blind judges score it, then
   **you cut**.
3. **Round 3, build.** The campaigns you keep get built to the long format and play-tested.

**Campaigns get two loops** (your shape):
- **Loop 1, pitches:** generate pitches by category, the two judges score them, then **Fable
  scores them against a goal you set**. The frame proposes 2 or 3 goals for you to pick from.
- **Loop 2, build:** a pitch you keep gets a beat sheet for 15 to 20 hours, broken down into
  Seren's files, then a play test. The cheap play test is your Legendary idea: walk the whole
  campaign in big choices, then play the first session properly with real dice.

**GPT red team:** when a batch is done, I put it in your vault as a document and draft "dispatch
to GPT: red-team this". You see it once, and your yes sends it. You boot GPT, it writes back to
CHATBOX, and I read the reply.

**How much runs on its own:** all the research, drafting, generating, scoring, Doorkeeper and IP
checks, beat walks, simulated play and picker pages, in parallel, while your phone is in your
pocket. What can't: the frames and the cuts. They're your taste, and the whole point. Realistic
for today: the frames (now), round 2 for items, scrolls, the Loom and campaign pitches (this
afternoon), and round 3 for two or three campaigns (into the evening). I can't see how many
tokens you have left; if I hit a limit, I'll stop cleanly and say where.

---

## 0. How every job below runs

- **Claude Code agents, not the Seren server.** Your expiring tokens are Claude Code's. The
  weaver on the server runs on Bedrock, which is SA's bill, and AWS signed out overnight anyway.
  Agents follow the weaver's own written rules, and the Doorkeeper (code) checks what they make.
- **A custom loop per job.** Same shape every time, but each loop's judges carry that job's
  matrix:
  1. **Scout:** what exists, what other games do, what's missing.
  2. **Whiteboard:** make lots, no judging.
  3. **Gauntlet:** try to kill each one (pressure-test).
  4. **Grumpy:** "who cares?" on the survivors.
  5. **Two blind judges score it,** Opus and Sonnet, without seeing each other's scores.
  6. **You cut it** on a Seren-style picker: yes, no, edit.
- **Scores are 1 to 3 on each axis, higher always better.** Anything the judges put more than
  a point apart is flagged for you. It's the method the mischief cut used, and it worked. Never
  a percentage.
- **Everything new is ours.** Our library sits beside the SRD one, marked as ours. Nothing from
  a non-SRD book, neither names nor mechanics. An IP judge reads every batch, and a hit is
  thrown out, not reworded.

---

## 1. Items a character carries: the sit-down defines them

You're right. Today `seat.py` copies the kit as lines of flavour, so the table shows it greyed
out. Proposal:

- **Plain gear** (a rapier, rope) links to the new SRD pages.
- **Everything else gets a small page at the sit-down,** from the character's own words: what
  it is, what it does (often nothing mechanical), and its hook if it has one. *The lute with the
  rose: a fine lute and a bard's focus. It was Mother's, and she'd want it back.*
- **Mechanics come only from a known shape:** our 10 homebrew item shapes, or the SRD. Never
  invented on the spot. Anything that needs more goes on `SEATING.md` for the DM.
- **Anything handed out mid-game gets the same,** through the DM's `article` step.

**Pick:** I build this now, while the agents run? It's small.

---

## 2. Territories to mass-produce, ranked

1. **The Loom's decks.** This feeds "Make your own" directly. Today it's 84 cards, seven decks
   of twelve. Make 30 to 40 per deck, each with its pulls.
   - *Score:* does its deck's job, is distinct from the other cards, sparks a story, plays
     solo, the weaver can use it.
   - *My take:* the highest value. Every from-scratch game draws from it.
2. **Our own magic items and curios.** The SRD gives 243 magic items. Ours would be built on our
   10 shapes (charge, conditional, consumable, disguise, inhabited, link, record, summon, tattoo,
   worn-passive), crossed with rarity and tone. Make about 200, keep 60 to 80.
   - *Score:* fun at the table, a story hook, balanced for its SRD rarity, a DM can run it from
     the page, original.
3. **Kits for the three published campaigns:** what Blood and Ink, Quire and Tallage hand out.
   Rewards, story documents (deeds, letters, ledgers), and one or two signature items each.
   - *Score:* belongs to this story, rewards a choice, and is never a key that solves the
     mystery for you.
   - *My take:* small, high quality. It uses the campaigns' secrets, which stay in the private
     repo.
4. **Scrolls.** Mostly free already: the SRD's Spell Scroll works with any SRD spell. What's
   worth making is *story* scrolls (letters, maps, deeds, wanted notices), which is the job
   board idea. Fold them into the kits and the notices.
5. **Villain moves.** 90 researched and scored; your cut was never made
   ([The Villain Cut](https://claude.ai/artifact/KUajGQbVNezf3PGXiX6yA9)). That needs your
   twenty minutes, not agents. The Director needs them.
6. **NPC role tables:** about 40, plus the adventurers and antagonists. The task list already
   says to score, categorise and maybe extend them. Agents can do the scoring and find the gaps.
7. **Feats.** The SRD has 17 and we have 27 homebrew shapes. Low priority, because feats touch
   balance.
8. **Spells: don't.** 339 SRD spells is plenty. New spells are a balance swamp, and the easiest
   place to drift into somebody else's IP.

**Pick:** which three run today? Mine: 1, 2 and 3, in parallel.

---

## 3. Campaigns at scale

Your idea: 5 or 6 categories, with 4 or 5 campaigns in each, woven, played out and scored.

**Categories (proposal):** Mystery (a death, a theft) · Heist and con · Journey and survival ·
Court and succession · Horror and the uncanny · Comedy and the absurd. Maybe Siege and war.

**Each campaign goes through:**
1. **Hand:** dealt from the Loom, leaning towards its category.
2. **Weave:** an agent follows `weave.py`'s own rules and schema. The Doorkeeper (code) passes
   it, or sends it back once.
3. **Book:** an agent writes it to the book writer's rules.
4. **Play it out:** two agents. A player with a style (the cautious one, the chaos agent, the
   talker; red team's scripted players), and a DM running `DM.md`, for 20 to 30 turns. Dice
   come from `gate.py`, so the rolls are real.
5. **Judge:** two blind judges read the book and the transcript.
6. **You pick** which become published campaigns.

**Score (1 to 3):** the hook (would you sit down?) · fronts that move without you · a rock you
can name · variety (talk, sneak, fight, think) · a surprise that was set up · solo fit · a DM
could run it from the book · the dials showed.

**Size:** 6 categories × 4 is 24 campaigns, and the play-outs are the expensive part. Start
with 6, one per category. Look at them, then run the rest.

**What else it buys us:** a test bed for `DM.md`, including the content rule's replay test,
and real numbers for the well: when does a rock actually run out?

**Pick:** these categories? And go?

---

## 4. The Legendary Campaign (later today)

- Your re-weave and chronicle between epochs is in
  ([The Forever Campaign](https://claude.ai/artifact/UwGiDabbknGaq5GF6HfMDu)).
- Still open: what the event is, what counts as ready, the player who never takes the step,
  trips per epoch, and what carries over.
- Agents could cut the 60 epoch-1 cards with judges, rerun the deck test, and draft the
  epoch-2 lanes.

---

## 5. The systems from two months ago (later today)

Where each one stands, from `TASKS.md`:

- **The well:** questions 1 to 6 decided. **Question 7's picks were never made**
  ([The Well Runs Low](https://claude.ai/artifact/YJMa5aTBwvRYpo2LPQYhYf)). After that: red
  team's full report, and a refresh of /next.
- **How a campaign ends, and whether characters survive:** the shape is decided. Still open:
  how many trips, and what carries over.
- **NPC and antagonist libraries:** score, categorise, extend. Making a town when you walk in,
  and the NPC ledger as data, are still undesigned.
- **Villain moves:** your cut (above).
- **The Director's pacing across sessions:** open.
- **The DM personas' allow and block lists:** not started.
- **A DM who knows you:** decided. Waits on player accounts and the Director.
- **The MCP rebuild:** the SDK pick, the probe test, weave jobs that survive a restart, the
  door as a form (Elicitation), the DM as skills.
- **The ticks (TICKER):** filed, and critical since yesterday.
- **Testing how the new play prompt behaves.**

**Pick:** which one first?

---

## What today's drafts found (for tonight)

All drafts are in `SEREN/sunday/` (private, uncommitted). The ones that change a decision:

- **Trips (`trip-data.md`):** in both your games, a woven story held about an hour of rock.
  **The length dial did nothing:** every clock gets four steps, whatever the dial says (`seat.py`).
  For 15 to 20 hours that's 7 to 19 trips, unless written chapters carry the hours. That backs
  writing the chapters.
- **Death (`ending-drafts.md`):** you decided on 30 Aug (table agreement): if the player's
  character dies, the campaign is over. `TASKS.md` still lists it as open, and the chronicle's
  last page offers a dead character "Continue {name}'s journey".
- **The ticks (`ticks-pace.md`):** four of your five pushes on Pim came on messages with no dice
  roll. If the ticks only ride on rolls, the small tick misses the moment it's for.
- **The Director (`director-spec.md`):** the rules on time between sessions disagree. There's a
  server clock (A8), away mode is "later", your "nothing happens without the player" (28 Nov),
  and today's DM moves villain clocks at session start.
- **The well (`well-redteam-draft.md`):** since 28 Nov the server spends a campaign's trips by
  itself, and nothing stops it starting another before a new rock exists.
- **MCP (`mcp-facts.md`):** the official SDK, 2.4.0 (18 Dec), now has Skills, and Skills over MCP
  is live in Claude. That takes away FastMCP's main draw; Tasks is its only edge left. The SDK
  page's advice is out of date.
- **Cost (`cost.md`):** a weave is about 17¢ to 31¢, and a trip 17¢ to 64¢. Nothing records real
  spend yet, so these are estimates.
- **Villain moves (`villains-rescore.md`):** re-scored for long games by two blind judges, and
  ready for your cut. They never disagreed by more than a point.
- **Legendary cards (`legendary-cards.md`):** ranked, with cut candidates. "Turn" (what a card
  becomes when magic wakes) is the weak axis, and three cards may break the deck's own rules.
- **The safety replay (`replay-ashlow.md`):** passed three runs out of three, but the DMs had read
  the answer key. A clean rerun is going now.

---

## The order I'd run today

1. **Now, unattended:** the Loom decks, our items and the campaign kits, as three custom loops
   in parallel.
2. **Meanwhile, with you:** I build the sit-down item pages; you make the villain cut.
3. **Afternoon:** campaigns at scale, the first 6.
4. **Evening:** the Legendary Campaign and the old systems, talked through.

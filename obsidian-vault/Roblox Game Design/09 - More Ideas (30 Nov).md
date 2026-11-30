---
tags: [roblox, concepts, scoring]
snapshot: 2026-11-30
---

# More Ideas: 30 Nov 2026

Back to [[00 - Home]] · Current pick: [[08 - Idea - Roll It Home]] · Rules: [[01 - My Design Rules]]

## Big pattern from today's competitor checks [Evidence: Roblox public API, 30 Nov 2026]
Most mechanic-based games **get millions of visits and great like ratios, then drop to almost nobody**:

| Game | Visits | Favourites | Liked | Playing now |
|---|---|---|---|---|
| Build Defense 🛡️ (mine + defend waves) | 73.8M | 1.79M | 93% | 106 |
| Catch A Zoo | 9.3M | 489K | 95% | **0** |
| roll the world 🌎 | 9.9M | 178K | 86% | 362 |
| Robong Survivors [CO-OP] | 7.0M | 41K | 95% | **4** |
| Moving Out! | 6.1M | 29K | 85% | 22 |
| Conquer The World WW2 (since 2023) | 336M | 943K | 81% | **3,888 (still going after 3 years)** |

**Lesson:** players will *try* fresh mechanics, but almost nobody builds the reason to come back. The one survivor, Conquer The World WW2, has endless replayable matches with other players. **Every idea below is designed around a return-tomorrow layer first.**

## Checked and rejected today (too crowded)
- **Deep-sea diving with oxygen:** DEEP, Loot the Deep, Diving Legends, Become a Deep Sea Explorer, Dive Down
- **Animal catching/lasso:** Catch A Zoo, Animal Expedition (752 playing, new), Catch And Tame!, Lasso Animals
- **Ghost vacuuming:** Grab a Ghost, Steal a Ghost, Catch a Ghost, Ghost Catchers, Clean all the Ghosts
- **Raft survival:** Survive on a Raft, Rusty Rafts
- **Bug catching:** Catch Bugs (launched Feb 2026, already has a vivarium for offline cash)

---

## 1. Drill & Defend (76/100): ⏸ SHELVED

> **Shelved after review:** it's two genres glued together. In a persistent game, the smart play is to stay underground, and if your defence just gets destroyed, defending feels pointless. Dome Keeper only works because losing the dome ends the whole run.

**Pitch:** Drill deep for treasure, but when the siren sounds, monsters attack your surface base. Get back up in time.
**Audience:** 7–13 · **USP:** greed vs. danger. "One more gem before the wave..."

**Loop (5):** Drill down → Grab gems → Race back up → Upgrade (drill, turret) → Survive the wave → drill deeper

**Anticipation hook:** a **rare vein glows** somewhere deep on each dig, visible on a mini depth meter. Do you risk going for it before the wave?

**Kid simplicity:** turrets fire automatically. Defending = standing near your base and tapping turrets to repair them. One currency (gems).

**Return tomorrow:** your base and upgrades persist. Personal depth record. Each layer down (Dirt → Crystal Caves → Lava → Core) reveals new monsters and rare gems. Offline: an auto-drill (upgrade) mines a little while you're away.
**Friends:** shared base, so one digs while one defends. That makes natural roles.

**Competitors:** Build Defense 🛡️ combines mining and wave defence, with **73.8M visits and 93% liked, but now 106 playing**. That proves demand and shows the leader's retention gap [Evidence]. Mining Defense: 0 playing. No Roblox game found with the **timed dig-down → rush-back** tension [Evidence: searches found none].
**Monetisation:** drill skins, an extra turret slot, a bigger gem bag, a "safety rope" dev product (teleport home once).
**Dev:** **Moderate-Difficult.** A grid-based diggable world (blocks, not smooth terrain), simple wave AI, turrets. Prototype ~2 weeks.
**Could fail because:** two modes (dig + defend) is more to learn. If kids ignore the waves, the tension disappears.

| Demand | Comp | Loop | Replay | Simple | Diff | Monet | Feas | **Total** |
|---|---|---|---|---|---|---|---|---|
| 13 | 12 | 13 | 12 | 7 | 8 | 7 | 4 | **76** |

---

## 2. Paper Rush! (74/100): ❌ DITCHED

**Pitch:** Ride your bike down the street and throw newspapers into mailboxes. Hit the golden house for huge tips, and dodge the dogs!
**Audience:** 6–13 · **USP:** a skill-based throwing game where *aim* matters. Throwing sims are just "click harder".

**Loop (5):** Grab papers → Ride the route → Throw at mailboxes → Get tips → Upgrade (bike, bag, new neighbourhood)

**Anticipation hook:** each route, **one random house is the Golden Customer** (50× tip), and sometimes a Diamond house appears. Everyone in the street races for it.
**Chaos events (on top):** a dog chases you, sprinklers come on, a garbage truck blocks the road, it starts raining papers. All great for clips.

**First minute:** spawn on a bike with 10 papers. A mailbox glows, you tap to throw, *thunk*, "+$5". 30 s later the golden house sparkles ahead. End of route: tips counted, and the shop shows a faster bike.

**Return tomorrow:** daily "special delivery" route, new neighbourhoods (Suburbs → Beach → Spooky Hill → Space Station), a bike collection, and personal-best route scores.
**Competitors:** no Roblox paper-route game found. Only browser/itch versions [Evidence]. Demand is **unproven** for this exact mechanic. It's inferred from throwing sims and delivery roleplay being popular [Assumption]. Classic risk: low competition might mean low demand.
**Monetisation:** bike skins/trails, paper skins (fish, pizza, glitter), a bigger bag gamepass, VIP servers.
**Dev:** **Easy-Moderate.** Bike = vehicle kit, papers = simple projectiles, houses = repeated modular builds. Prototype ~1 week.
**Could fail because:** it might feel repetitive after a few routes without varied neighbourhoods and events.

| Demand | Comp | Loop | Replay | Simple | Diff | Monet | Feas | **Total** |
|---|---|---|---|---|---|---|---|---|
| 7 | 11 | 13 | 9 | 10 | 8 | 7 | 9 | **74** |

---

## 3. Tiny Nations (72/100): ⭐ developed further in [[10 - Idea - Tiny Nations (Top-Down)]]

**Pitch:** The "run a country" feeling from [[02a - ARMAGEDDON Teardown|ARMAGEDDON]], made simple enough for a 7-year-old, in 12-minute rounds.
**Audience:** 9–14 (older than the others) · **USP:** the only kid-sized territory game.

**Loop (4):** Claim land → Land earns coins → Build one thing (tower / wall / cannon) → Attack a neighbour → claim more land
**Anticipation hook:** every 3 minutes a **supply drop** lands in no-man's land, and whoever grabs it gets a mega-cannon.
**Comeback rule:** if you're wiped out, you respawn as a small "rebel" country in a free corner. Never out for good. (This fixes ARMAGEDDON's harshness.)
**Freedom:** stationary, but you're **controlling** something big, which [[01 - My Design Rules]] says is OK.

**Competitors [Evidence]:** Conquer The World WW2 has **3,888 playing, stable for 3 years, 81% liked**. ARMAGEDDON ~1K. Both are complex and skew older. Territory Conquest (simple) is near zero. **Demand is steady but smaller.** This is the one game type in today's checks that keeps its players.
**Monetisation:** flags and country skins, cosmetic troop colours, private matches with custom rules, a "start with 2 tiles" boost in casual mode only.
**Dev:** **Difficult.** Map networking for 30–50 players, balancing, bots to fill servers. Prototype ~2 weeks (hex grid, 4 bots).
**Could fail because:** strategy may never reach the under-13 core, however simple it is.

| Demand | Comp | Loop | Replay | Simple | Diff | Monet | Feas | **Total** |
|---|---|---|---|---|---|---|---|---|
| 9 | 11 | 12 | 14 | 7 | 8 | 7 | 4 | **72** |

---

## 4. Horde Hero (66/100)

**Pitch:** Walk, and your hero attacks automatically. Survive 10 minutes of growing monster hordes and pick a new power every level.
**Loop (4):** Move & dodge → Collect XP gems → Pick 1 of 3 powers → Survive → unlock heroes
**The retention fix Robong lacked [Prediction]:** a **persistent hero camp** that grows from what you bring back (gold from runs → buildings that give permanent bonuses), daily challenge maps, and a hero collection.
**Competitors [Evidence]:** Robong Survivors [CO-OP] had **7M visits and 95% liked, but now 4 playing**. Proven first-play fun. Retention failed.
**Dev:** **Difficult.** Hundreds of enemies need client-side simulation.
**Could fail because:** the same thing that killed Robong. The camp has to be genuinely compelling, not just a menu.

| Demand | Comp | Loop | Replay | Simple | Diff | Monet | Feas | **Total** |
|---|---|---|---|---|---|---|---|---|
| 11 | 11 | 13 | 9 | 8 | 5 | 6 | 3 | **66** |

---

## Ranking
| # | Idea | Score | Best for |
|---|---|---|---|
| — | [[08 - Idea - Roll It Home]] | 80 | Still the top pick |
| 1 | Drill & Defend | 76 | Strongest demand evidence (Build Defense's 73.8M visits) |
| 2 | Paper Rush! | 74 | **Easiest to build.** Fresh, but demand is unproven |
| 3 | Tiny Nations | 72 | Best long-term retention evidence, smaller and older audience |
| 4 | Horde Hero | 66 | Proven first-play fun, highest retention risk |

**My suggestion [Prediction]:** if you want a second prototype, build **Paper Rush!**. It's the cheapest to test (~1 week), and a quick test answers its biggest unknown (is there demand?) before you commit.

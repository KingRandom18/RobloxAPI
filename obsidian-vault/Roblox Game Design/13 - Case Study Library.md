---
tags: [roblox, case-studies, reference]
snapshot: 2026-11-30
---

> Back to [[00 - Home]] · Patterns: [[14 - Success and Failure Patterns]] · Source file for the skill: `.claude/skills/roblox-game-ideation/references/case-studies.md`

# Roblox Case Study Library

> ⚠️ **Reference only. Do not copy.** These games are here to learn what went well and what went wrong. Never clone one 1:1 or reskin it with a new theme. Take the *lesson*, not the game.

Snapshot: **30 Nov 2026**. Live numbers come from the Roblox public API (`games.roblox.com`) on that date: **playing now** (one moment, not a monthly average), lifetime visits, favourites, like % (up/(up+down)).
Refresh with `scripts/roblox_stats.py <placeId>...` before relying on any number.

Labels: **[E]** evidence (sourced) · **[C]** community/commentary (Reddit, DevForum, fan wiki, blogs: directional, not proof) · **[A]** my assumption.

---

## A. Evergreens (years old, still big)

### Adopt Me! (Uplift Games), pet raising / trading RP
- **Live:** 478K playing · 45.6B visits · 29.9M fav · 86% · since 2017 [E]
- **Did well:** trading economy makes pets social currency. Frequent events/pets. Family-roleplay freedom.
- **Did badly:** had a 122K single-day drop in one period. Theories were migration to Dress To Impress and algorithm shifts [C, RoWatcher, speculative].
- **Why it lasts:** social status + trading never "finishes". Events re-activate lapsed players [A].
- **Lesson:** a **social economy** outlives any single mechanic.

### Brookhaven 🏡RP (Voldex), social roleplay
- **Live:** 329K · 90.0B visits (most on Roblox) · 31.3M fav · 86% · since 2020 [E]
- **Did well:** total freedom, houses/cars, roleplay with friends. No goal needed.
- **Did badly:** no progression [A].
- **Lesson:** freedom + friends is the biggest audience on Roblox, but it's unbeatable as a genre for a solo dev.

### Blox Fruits (Gamer Robot Inc), anime grind RPG
- **Live:** 301K · 65.7B · 20.3M fav · **92%** · since 2019 [E]
- **Did well:** grind-gated progression, fruit meta shifts each update, trading rare fruits, PvP, codes that shorten the grind [C].
- **Did badly:** grind can feel repetitive. Long waits between big updates [C].
- **Lesson:** **meta churn + rare-item trading** keeps a grind game alive for years.

### Murder Mystery 2 (Nikilis), round-based social deduction
- **Live:** 130K · 32.5B · 25.0M fav · 91% · since **2014** [E]
- **Did well:** 2–3 minute rounds, a random role each round (anticipation every round), knife/gun skin trading.
- **Lesson:** **short rounds + a random role** = endless replay with minimal content.

### Bee Swarm Simulator (Onett, solo dev), incremental collector
- **Live:** 57K · 4.7B · 6.6M fav · **96%** · since 2018 [E]
- **Did well:** deep but readable collection (bees). A **yearly Beesmas event pulls lapsed players back** (reported peaks of 147–170K) [C]. Group/club rewards for loyal players [C].
- **Did badly:** update gaps are long, per community talk [C, unverified].
- **Lesson:** a **solo dev can hold an audience for 8 years** with a beloved collection and one reliable seasonal event.

### Natural Disaster Survival (Stickmasterluke), round survival
- **Live:** 7.2K · 4.6B · 12.0M fav · 91% · since **2008** [E]
- **Did well:** one-sentence concept ("survive the disaster"), 1-minute rounds, random disaster each round, physics chaos.
- **Lesson:** **random event + short round** is timeless. Almost zero content upkeep.

### Tower of Hell (YXceptional), rage obby
- **Live:** 23K · 29.5B · 12.2M fav · **74%** (lowest of the big ones) · since 2018 [E]
- **Did well:** a random tower every round, no checkpoints, a timer. Pure skill, very streamable.
- **Did badly:** frustration. A quarter of voters dislike it [E for the ratio, A for the cause].
- **Lesson:** harsh can be huge, but **expect a lower like ratio**. Fine for a skill audience, wrong for "everyone".

### RIVALS (Nosniy Games), competitive shooter
- **Live:** 137K · 19.6B · **98.7M fav** (by far the most) · 94% · since 2024 [E]
- **Did well:** **input-based matchmaking** (mobile vs mobile, PC vs PC) [C, RoWatcher]. Skill-based, no paid advantage. ~One big update every 5 weeks [C]. Filled a gap: "shooters rarely succeed on Roblox".
- **Lesson:** **fairness + steady cadence** makes a competitive game evergreen. Matchmaking by device matters on a mobile-heavy platform.

### The Strongest Battlegrounds (Yielding Arts), anime fighting
- **Live:** 48K · 19.7B · 7.9M fav · 84% · since 2022 [E]
- **Lesson:** a simple moveset + flashy anime clips = YouTube fuel. A long life from PvP alone [A].

### Pet Simulator 99 (BIG Games), pet collection / hatching
- **Live:** 104K · 2.7B · 2.2M fav · 95% · since 2022 [E]
- **Did well:** polish, huge content cadence, huge marketing machine.
- **Did badly:** "pay-to-win is the dominant complaint". Selling better odds at the core random outcome, **power creep** devaluing old pets (some non-event pets lost 40% value overnight), NFT tie-in and DMCA controversies [C, RoWatcher, ~2 years old].
- **Lesson:** aggressive monetisation can still earn, but it **burns goodwill**. A solo dev can't survive the backlash a big studio can.

### Pet Simulator X (BIG Games), predecessor
- **Live:** 696 · 9.0B · 6.0M fav · 91% [E]
- **Lesson:** **sequels cannibalise their own predecessor.** The audience moves, it doesn't grow (see also Grow a Garden 2 below).

### Royale High · Piggy · Jailbreak · Arsenal · Prison Life (fallen evergreens)
| Game | Live | Visits | Like | Main cause of decline |
|---|---|---|---|---|
| Royale High | 4.5K | 10.5B | 86% | [A] audience aged out, dress-up competition |
| Piggy | 4.8K | 14.5B | 90% | [C] pandemic/YouTube surge faded, the loop got repetitive once maps were learned, **convoluted storyline alienated young players** |
| Jailbreak | 4.6K | 8.1B | 88% | [C] **hackers/hackbots** wrecked cop-vs-robber interaction, less content from star YouTuber (KreekCraft), lost front-page spot |
| Arsenal | 2.3K | 6.3B | 89% | [C] **veteran-dominated lobbies. Newbies get stomped and quit**, weapon-balance complaints |
| Prison Life | 4.9K | 3.1B | 85% | [A] dated, no meaningful updates |

**Lessons:** protect new players from veterans · anti-cheat is part of the design · don't depend on one influencer · keep the story out of the way of young players.

---

## B. Viral rockets of 2024–2026 (huge spike, then a steep fall)

> **The Million-Player Curse [E, MaxPower Gaming]:** of 28 Roblox games that hit 1M CCU, the **median fell 90.9%** from its best month, and 57% were down ≥90% by Sept 2026.

### Steal a Brainrot (BRAZILIAN SPYDER), stealing / idle collect
- **Live:** 43K · **74.6B** · 29.8M fav · 85% · since May 2025. Peak ~25M CCU (Roblox record) [E]
- **Did well:** a conveyor belt for buying + **stealing from other bases**. Base lock timer (30–60 s, longer with rebirths). A thief is slowed and exposed, and hitting them returns the item [C]. A meme theme at the right moment. **Filmable emotion** ("kids crying after being robbed") [C].
- **Did badly:** the meme theme ages. Clone flood (4+ lawsuits) [E].
- **Lesson:** **theft + defence timers** create drama, and drama creates videos. The theme is the expiry date.

### Grow a Garden (The Garden Game), farming / idle
- **Live:** 19K · 36.0B · 11.5M fav · 90% · since Mar 2025. Peak 22.4M (Aug 2025) [E]
- **Did well:** dead-simple loop, offline growth, weather mutations as an anticipation hook, admin-abuse events as spectacle.
- **Did badly [C]:** **duplication exploits inflated the economy** ("legitimacy collapse"), new players priced out. Gardens filled up, so players deleted plants to make room. **New systems and menus overwhelmed new players** (complexity creep). Monthly averages fell 19–41% every month May→Oct 2026. Bot-inflation concerns [E, Wikipedia].
- **Grow a Garden 2** (May 2026) reached 1.67B visits by Sept. **Far slower than the original** [C].
- **Lesson:** protect the economy (anti-dupe), **keep the new-player path as simple as launch day**, and a sequel doesn't reset the hype.

### 99 Nights in the Forest (Grandma's Favourite Games), co-op survival horror
- **Live:** **178K** · 30.8B · 10.4M fav · 91% · since Mar 2025 [E]. Still near the top 20 months later.
- **Did well [C]:** "a social game disguised as survival horror". **Natural co-op roles** (gather / build / scout). A clear goal with an open method. A **day/night pressure loop**. Randomised loot per run. Slapstick panic moments. Frequent updates and seasonal events.
- **Did badly [C]:** overwhelming for solo/new players.
- **Lesson:** **co-op roles + a day/night threat + randomised runs** = a viral hit that also retains. The best counter-example to the curse.

### Dead Rails (RCM Games), co-op train-ride survival
- **Live:** 18K · 6.7B · 6.2M fav · 93% · since Jan 2025 [E]
- **Lesson [A]:** a run-based co-op journey with high likes, but a smaller tail than 99 Nights. Probably less run variety. Unverified: no good decline analysis found.

### Dress To Impress (teen dev Gigi), fashion competition
- **Live:** 43K · 11.4B · 7.9M fav · 91% · since 2023. Peak ~250K+ (Sept 2024) [E]
- **Did well [E/C]:** dress-up + **voting/runway** (social-media mechanics). **TikTok-native** (celebrity streams: James Charles, Madison Beer). A creator expression game, so it's endlessly new.
- **Did badly [C]:** **the VIP gamepass gives paying players an edge in a voting contest.** Players felt they "no longer have a fair chance". Novelty fade.
- **Lesson:** **never sell an advantage in a judged/social competition.** It poisons the core fun.

### Blade Ball (Wiggity.), reflex PvP
- **Live:** 17K · 6.6B · 13.2M fav · 93% · since 2023 [E]
- **Lesson [A]:** a one-button skill mechanic (deflect the ball) spreads fast. A small mechanic surface means a ceiling on longevity. No good decline analysis found.

### Toilet Tower Defense (Telanthric), meme tower defence
- **Live:** 59K · 6.3B · 1.9M fav · 86% [E]
- **Risk event [C]:** the place was **taken down/under review over copyright** for a period. A copy listing later grew.
- **Lesson:** **IP risk is existential.** Meme/parody themes built on someone else's IP can vanish overnight.

### Bubble Gum Simulator INFINITY (Rumble Studios), clicker / hatch
- **Live:** 10K · 0.63B · 0.30M fav · **97%** · since 2024 [E]. Peak reported ~360K (May 2025) [C, conflicting data].
- **Lesson [A]:** even a 97%-liked, polished sequel of a known brand falls ~95% after launch. **Likes ≠ retention.**

### Sol's RNG (Sol's Studio), RNG aura collecting
- **Live:** 62K (with an Ado collab event) · 2.3B · 1.1M fav · 91% [E]
- **Did well:** "the next roll could be legendary" every second. **Collabs/events spike it** (current Ado collab).
- **Lesson:** RNG works when **the roll itself is a show**. Most RNG copycats spike and fade within months [C].

### Fisch (Fisching), fishing / exploration
- **Live:** **79K** · 5.2B · 3.8M fav · 91% [E]
- **Story [C]:** declined during a pay-to-win phase. Came back (230K reported in June 2026) after the creator regained control and **removed pay-to-win**.
- **Lesson:** **removing P2W can revive a game.** Fairness is a growth lever.

---

## C. Mechanic spikes that died (high visits + high likes, near-zero now) [E, all 30 Nov 2026]
| Game | Visits | Fav | Like | Playing | What it lacked [A] |
|---|---|---|---|---|---|
| Balloon Simulator 🎈 | 73.5M | 1.96M | 91% | **0** | No updates since Feb 2026. Distance-only goal |
| Build Defense 🛡️ | 73.8M | 1.79M | 93% | 106 | Mining + defend with no long goal |
| Balloons And Ropes | 50.1M | 84K | 87% | 185 | Pure sandbox |
| roll the world 🌎 | 9.9M | 178K | 86% | 362 | Restart-for-stars only, no base, no offline |
| Catch A Zoo | 9.3M | 489K | 95% | **0** | Collection with no reason to return |
| Robong Survivors | 7.0M | 41K | 95% | 4 | No persistent meta |
| Territory.io | 7.0M | 9K | 79% | 5 | 6-player servers, painting only |
| Moving Out! (Roblox) | 6.1M | 29K | 85% | 22 | Rounds with no long goal |
| Moving House Simulator! | 3.8M | 4K | 65% | 74 | Low quality |
| Destroy a House 🏠 | 1.4M | 5K | 73% | 4 | Theme-only (demolition wave) |
| Own a Demolition Company | 1.5M | 28K | 79% | 22 | Theme-only |
| Be a Tornado 🌪️ | 0.6M | 10K | 62% | 0 | Weak execution |

**Lesson:** this is the most common outcome on Roblox. **High favourites + ~0 playing = proven demand + a retention gap. That's the opportunity signal.**

---

## D. Collapsed by policy / safety / IP
- **MeepCity** (alexnewtron): **73 playing**, 16.3B visits, 14.8M fav [E]. After safety reporting, Roblox had **Parties removed, then bios, avatar editor and custom outfits**. Community estimates are an 80%+ loss. It was averaging ~5K before the last removals [C].
- **Toilet Tower Defense:** copyright takedown period [C].
- **Real-world war games** (e.g. Ukraine/Russia themes) removed for violating standards [E, Scotsman].
- **Be Dead Forever Simulator:** marked **Unrated** (no age questionnaire) and became unplayable while its creator was inactive [E, Kotaku].
- **Lesson:** design for safety from day 1 (no private unmoderated social spaces for kids, no real-world conflicts, fill in age ratings, own your IP).

---

## E. Niche / strategy references
| Game | Live | Visits | Like | Note |
|---|---|---|---|---|
| Conquer The World WW2 | 3,888 | 336M | 81% | Stable for 3 years. Matches are endlessly different |
| ARMAGEDDON ☢️ Nuclear World War | 979 | 1.9M | 66% | ~7-step loop, MAD ending, 13–16+ |
| Emergency Response: Liberty County | 2.3K | 1.6B | 91% | Serious RP for older players |
| Da Hood | 2.3K | 3.0B | **71%** | [C/A] toxicity, exploiters |

## F. Cleaning / chores wave (2026)
- **Clean The Library:** released 26 May 2026, peak 84K (June) [C, trackers]. Spawned supermarket, toy-store, museum, ghost, haunted-house and leaf clones within weeks [E, Kotaku].
- **Lesson:** a fresh calm "satisfying" theme spikes fast, and **the copy window is ~2–4 weeks**.

---

## H. Trap / bait creature catching [E, 30 Nov 2026]
| Game | Visits | Fav | Like | Playing |
|---|---|---|---|---|
| Wild Trap (closed) | 367K | 905 | 87% | 0 |
| Trap it 🧀🐀💰 | 407K | 1.4K | 78% | 0 |
**Lesson:** the trap-and-wait verb has been tried twice and **never spiked**. That's low demand, not a retention gap (compare section C).

## I. Creature fusion & taming (crowded, 30 Nov 2026) [E]
| Game | Created | Visits | Fav | Like | Playing |
|---|---|---|---|---|---|
| Catch And Tame! (Manta Games) | Nov 2025 | **471M** | 1.29M | 98% | 524 |
| Impossible Animals (fuse into hybrids) | Sep 2026 | 20.3M | 144K | **98.6%** | 1,286 (rising) |
| Catch A Pet And Ride it! | Oct 2026 | 4.3M | 24K | 97% | **4,692 (rising)** |
| Creatures Tycoon (fuse, 500+ creatures) | 2018 | 34M | 150K | 77% | 0 |
**Lessons:** creature collecting with a taming/fusion twist has huge demand (471M visits in a year) and *very* high like ratios, but it's packed with new, live competitors. Catch And Tame! shows the spike-and-fade again (471M visits → 524 playing). A new creature game needs a twist none of these have, and a retention layer.

## J. Base raiding (30 Nov 2026) [E]
| Game | Created | Visits | Like | Playing |
|---|---|---|---|---|
| Build to Defend Loot | Jan 2026 | 140M | 86% | 1,089 |
| Base Raiders | 2018 | 92M | 70% | 0 |
| Kingdom Clash (offline bases, troop raids) | Oct 2026 | 0.56M | 92% | 343 |
| Kite Combat (kite fighting) | 2024 | 126M | 81% | 908 |
| Catch A Meteor! / Steal a Meteor! | 2026 | n/a | n/a | n/a: meteor-catching is taken |
| Build a Dinosaur, Brush a Fossil, Dig a Fossil, Dig All Dinos | 2025–26 | n/a | n/a | n/a: fossil assembly is crowded |
**Lesson:** raid/defend has big demand (140M in 11 months), and live raids lead to stomping (Base Raiders 70%).

## G. DevForum lessons (developers diagnosing their own games) [C]
- Mining sim dev: **D1 ~5%**. Funnel showed **almost half of players never looked at the game**, partly due to a long fake loading screen.
- Another dev: **lost 30% of players in the first minute**. Cause was UI clutter and onboarding.
- Rage Simulator: **players vanished as soon as paid sponsoring stopped.** Ads buy visits, not retention.
- Algorithm threads: "a large boost of players for a little while, then a HEAVY drop off".
- Community rule of thumb: **D1 below 25–30% is a red flag** (unofficial). Note: GameAnalytics' broader sample puts the *median* D1 at ~10% [E], so use Roblox's own similar-game benchmark in Creator Analytics as the real yardstick.
- Advice site: games without meaningful updates every **2–4 weeks** erode predictably [C].

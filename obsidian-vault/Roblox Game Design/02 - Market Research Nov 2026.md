---
tags: [roblox, market-research]
snapshot: 2026-11
---

# Market Research: November 2026

Back to [[00 - Home]] · Sources: [[07 - Sources]]

> **Data caveat:** all player numbers come from third-party trackers (RoStats, Statroblox, rblxdb, RoWatcher, Earnaldo). They disagree with each other, and Roblox doesn't publish official per-game CCU. Retention, revenue and demographics per game are **not publicly available**. Anything marked [Assumption] is my judgement, not data.

## Platform context [Evidence]
- Roblox daily active users fell from **152M to 123M** over three quarters. The stock dropped ~70% after Q2 2026 results.
- The CFO blamed a lack of "vintage viral games". Players shifted to evergreen games that monetise less per hour.
- **June 2026:** the recommendation algorithm now judges games on a **28-day window** (it used to be 7 days), and Roblox is deliberately prioritising retention over short-term spending.
- **What this means for you [Prediction]:** a short viral spike followed by a crash is worth less than before. A game kids come back to every day gets pushed harder. That matches rule 4 in [[01 - My Design Rules]].
- Retention benchmarks (GameAnalytics data via a Substack summary, Aug 2025–Jul 2026, 500+ games; not verified against the original report): **median D1 ≈ 10.3%, D7 ≈ 1.6%. Top 1%: D1 ≈ 22%, D7 ≈ 9%.** The old "20% D1 is good" rule of thumb is probably inflated.

## Game database

| Game | Genre | Avg CCU (source, date) | Trend | Core loop | Main attraction | Weakness |
|---|---|---|---|---|---|---|
| **Steal An Egg** | Stealing / pet / speed | ~822K avg Nov (RoStats); ~1.4M avg per Statroblox | **#1 right now** | Train speed → steal egg from a biome nest → carry it to base → hatch pet → pet earns cash → upgrade | Theft tension, secret-egg spawn announcements, speed gates per biome | Same format as hundreds of clones. Being robbed is harsh for young kids [Assumption] |
| Brookhaven RP | Social roleplay | ~370K (Statroblox) | Stable for years | No loop: houses, cars, roleplay | Total freedom, social | No progression. Impossible to dethrone |
| Murder Mystery 2 | Round-based social deduction | ~364K (Statroblox) | Stable evergreen | Join round → get role → survive/find murderer → earn → skins | Short rounds, friends, knife/gun skin trading | Old, but entrenched |
| 99 Nights in the Forest | Co-op survival rounds | ~151K avg, 1.45M peak (RoStats Nov) | Strong, still growing (+21% day-on-day spike 24 Nov) | Gather → build up the camp → survive the night → unlock classes | Playing with friends, scary nights, clear goal (survive 99 nights) | Long runs. Needs friends |
| RIVALS | Competitive shooter | ~148K avg (RoStats Nov) | Stable | Match → win → unlock/skin | Skill, older kids | Older audience, needs skill |
| Steal a Brainrot | Stealing / meme collectibles | ~138K avg Oct 2026 (ROLearn) | **Declining** (25M peak in 2025) | Buy brainrot → it earns cash → steal others' → defend base | Meme characters, theft drama | Meme theme ages fast. Clone flood |
| Grow a Garden | Farming / idle | ~20–31K recent (trackers) | **Collapsed** from 22.4M peak (Aug 2025) | Buy seeds → plant → harvest → sell → better seeds | Weather/events, offline growth, trading | Spike was event- and admin-abuse driven. Bot-count concerns |
| Fisch | Fishing / exploration | ~48K live (rblxdb) | Comeback after creator **removed pay-to-win** | Cast → minigame reel → sell → better rod → new islands | Exploration + rare fish | Complex for small kids |
| Fish It! | Fishing (stripped down) | Reports range from 270K to 1M+ in late 2025 | Grew as Fisch declined | Cast → click to reel → sell → upgrade | Simplest fishing loop on Roblox | Thin depth [Assumption] |
| Sol's RNG | RNG / collection | ~50–70K (2026 reports) | Slowly declining, but 2+ years alive | Roll → get aura → equip/collect → buy luck → roll | "Next roll could be legendary" | Outlier. Most RNG games spike and die |
| Clean The Library | Cleaning (real-world chore) | Peak 84K (June 2026) | Spawned a whole cleaning wave | Clean → earn → upgrade tool → bigger area | Satisfying, calm, all ages | Instantly copied (supermarket, toy store, museum...) |
| Throwing Simulator / Launch a Wheel | Throw sim | ~5K / ~10.6K | Long tail | Train → throw → earn → upgrade → pets | Big numbers | Small, crowded |
| **ARMAGEDDON ☢️ Nuclear World War** | Real-time territory strategy | **979 playing** (Roblox API, 30 Nov 2026) | Small but alive; updated 21 Nov 2026 | Found nation → grow territory → research weapons/defences → strike rivals → (Doomsday Clock ends the match) | Controlling a whole country, nukes, alliances and betrayals, 100-player servers | 66% like ratio (3,612 up / 1,842 down). Lots of systems for young kids. See [[02a - ARMAGEDDON Teardown]] |
| RoFront [World PvP] | Map-based grand strategy | Unknown | Niche | Hold land → build army → attack → nukes | Controlling a country | Older/niche, hard networking |

## Reverse engineering: what the winners share
1. **Instant physical verb.** Steal, throw, plant, cast, roll. You do the core action within 10 seconds.
2. **A visible "next thing".** The next biome is gated by speed, the next seed is in the shop, the next island is on the map.
3. **Random anticipation layered on top of the loop.** Secret eggs, weather mutations, aura rarity. It's why players stay longer than they meant to.
4. **Income that keeps working while you're away** (pets earn, plants grow), so tomorrow there's something waiting.
5. **Other players as content.** Stealing, trading, showing off a rare pet. Social proof makes people want things.
6. **What kills them:** themes that age (brainrot), event-dependent spikes (Grow a Garden), pay-to-win backlash (Fisch's fall, then its recovery once P2W was removed).

## Competitor-gap lessons
- Fisch shows **removing pay-to-win can bring players back**. Fair monetisation is a competitive advantage, not charity.
- Fish It shows that **a simpler version of a complex leader can overtake it**. That's a repeatable strategy.
- Grow a Garden shows **a viral peak isn't a business**. Sustained D7 is.

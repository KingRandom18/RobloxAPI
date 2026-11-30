---
tags: [roblox, concept]
snapshot: 2026-11-30
score: 78
---

# Raid Their Base (78/100)

Back to [[00 - Home]] · Rules: [[01 - My Design Rules]] · Evidence: [[13 - Case Study Library]]

**Pitch (9 words):** Build a trap base, raid others, steal their gold.

## Loop
**Raid → Steal gold → Buy traps → Get raided → Take revenge**

## Twist (what makes it not a reskin)
- You **run in yourself**, dodging traps, against a base whose owner is **offline**. No live griefing.
- When you're raided you get a **shield** (a few hours) and a **revenge button** that raids them back.
- Your vault fills with gold while you're away, so there's always something to protect and something waiting.

## Hook
Every few minutes a **Jackpot Base** (golden vault) appears. Everyone races to raid it.

## Rule checks
| Rule | ✓ |
|---|---|
| Title of 5 words max, says the action | "Raid Their Base" (3) |
| Pitch of 10 words max | 9 |
| Exciting activity | Stealing, traps, beating players, revenge |
| All ages | Heist fantasy, cartoon traps |
| Proven loop + real twist | Build/raid/steal is proven. Async in-person raids + revenge + shields change the decisions |
| Return tomorrow | "You were raided 3 times!" → revenge. The vault filled offline |

## Competitors [Evidence: Roblox API, 30 Nov 2026]
| Game | Created | Visits | Like | Playing | Lesson |
|---|---|---|---|---|---|
| Build to Defend Loot | Jan 2026 | **140M** | 86% | 1,089 | Huge demand for raid/defend, then faded |
| Base Raiders | 2018 | 92M | **70%** | 0 | Live raids → stomping and frustration |
| Kingdom Clash | Oct 2026 | 0.56M | 92% | 343 | Offline raidable bases, but **you raid with troops**, not in person. Closest rival, watch it |

## Fairness (failure-pattern fixes)
- **F6:** raid targets matched by base level. New players protected on day 1.
- **F11:** you can lose at most ~20% of your vault per raid, then a shield kicks in.
- **F7:** everything server-side. Trap hits are checked on the server.
- **F4/F10:** snap-grid building, plus ready-made base layouts for new players.
- **F5:** shields can't be bought. Cosmetics and convenience only.

## Pre-mortem: "3 months later, 50 players"
1. "Raids got boring" → many trap types, random Jackpot Bases, weekly trap.
2. "Big players crushed me" → level matching + loss cap + shields.
3. "Building was confusing" → presets, one-tap placement.

## Monetisation
Trap skins, vault and base themes, raid emotes, an extra build slot, VIP servers. No paid shields or power.

## Development
**Moderate-Difficult.** Save each base as a grid in DataStore. Load another player's layout into a raid instance. Trap scripts, raid log, revenge queue.
Prototype ~2 weeks: one base grid, 3 traps, raid a saved base, steal gold, raid log + revenge.

## Scores
| Demand | Comp | Loop | Replay | Simple | Diff | Monet | Feas | **Total** |
|---|---|---|---|---|---|---|---|---|
| 13 | 10 | 13 | 13 | 8 | 8 | 8 | 5 | **78** |

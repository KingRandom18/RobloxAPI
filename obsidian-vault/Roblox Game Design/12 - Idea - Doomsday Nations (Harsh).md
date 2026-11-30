---
tags: [roblox, concept, strategy]
snapshot: 2026-11-30
score: 72
audience: 13+
---

# Doomsday Nations: ARMAGEDDON, but better (72/100)

Back to [[00 - Home]] · Based on [[02a - ARMAGEDDON Teardown]] · Replaces the soft version in [[10 - Idea - Tiny Nations (Top-Down)]]

> **Your call:** keep it **harsh**. Real elimination and real stakes. Per your own rule ([[01 - My Design Rules]]), that plus a 5-step loop puts it at **13+**, a smaller market than the ball games. Conquer The World WW2 (3,888 playing, 3 years) and ARMAGEDDON (979) show the size of the niche.

## Pitch
No avatar, top-down map, NPC citizens. Grow your nation, build a nuclear arsenal, and be the last nation standing before the Doomsday Clock hits midnight.

## What stays harsh
- **Real elimination.** Lose your capital and you're out of the round.
- **Nukes wipe land.** Craters can't be claimed for a while.
- **Betrayal is allowed.** Alliances can be broken.

## What we change to make it better than ARMAGEDDON
| ARMAGEDDON problem | Our fix |
|---|---|
| ~7-step loop, big tech tree (tactical → ICBM → MIRV → orbital, SAM/radar/ABM/lasers) | **5-step loop, 6 things to build:** 3 attack tiers (Missile → Rocket → Nuke) and 3 defence tiers (Wall → SAM → Shield Dome) |
| Midnight = everyone loses (mutually assured destruction) [Assumption: a likely source of the 66% like ratio] | Midnight = **the biggest surviving nation wins**. The clock creates pressure without wiping everyone's effort |
| Elimination = sit and wait | Rounds are **12 minutes max**, and when you're eliminated you get **instant requeue** into the next match (or spectate) |
| Big players snowball | The leading nation is marked as **Superpower 🎯**: everyone does +25% damage to it, and alliances are capped at 2 nations, so no dogpile mega-teams |
| Real-world map | **Fictional, procedurally generated continents.** Every round is a new map, and it avoids Roblox's rules on real-world conflicts (Roblox has removed war games depicting real events) |

## Core loop (5 steps)
**Claim land → Earn → Build a weapon or defence → Strike a rival → Claim the ruins**

## Anticipation hook
- The **Doomsday Clock** ticks closer with every nuke. Everyone feels it.
- **Uranium drops** every 2 minutes in no-man's land. Claim the tile to get a free nuke.

## Return tomorrow
Ranked ladder with seasons (Bronze → Superpower), nation level, and cosmetics that **look great in a nuke war**: explosion effects, missile trails, flags, capital styles. Daily map type (archipelago, pangaea, ice world).

## Monetisation (no pay-to-win)
Explosion and mushroom-cloud skins, missile trails, flags and nation names, citizen skins, private servers with custom rules, cosmetic season pass. Explosions are the moment everyone watches, so their skins are the best-selling cosmetic slot [Prediction].

## Development
**Difficult.** Server-authoritative tile map (e.g. 60×60), missile flight + interception maths, matchmaking/requeue, bots, ranked DataStore. Prototype ~2 weeks (claim + 1 missile + 1 SAM + clock + elimination).

## Scores
| Demand | Comp | Loop | Replay | Simple | Diff | Monet | Feas | **Total** |
|---|---|---|---|---|---|---|---|---|
| 9 | 10 | 12 | 14 | 6 | 8 | 8 | 5 | **72** |

## Why it could fail
- It's a 13+ niche. Even a great version may top out in the low thousands of CCU.
- It competes head-on with ARMAGEDDON and Conquer The World WW2, which already have communities.
- Elimination still stings. Instant requeue only helps if matchmaking is fast, which needs enough players or good bots.

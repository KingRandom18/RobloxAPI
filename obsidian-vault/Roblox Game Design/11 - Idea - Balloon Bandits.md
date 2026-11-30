---
tags: [roblox, concept]
snapshot: 2026-11-30
score: 81
---

# Balloon Bandits! (81/100)

Back to [[00 - Home]] · Sibling idea: [[08 - Idea - Roll It Home]]

## Pitch
Tie balloons to anything and float it up to your sky island. But while it's floating, **other players can pop your balloons** and steal it on the way down.

**Audience:** 6–13 · **USP:** Steal An Egg's "carry it home before someone takes it" tension, with a new physical verb: **judging how many balloons it takes to lift something**.

## Core loop (5 steps, egg-simple)
**Find something → Tie balloons to it → It floats up to your island (pop-able on the way!) → It earns coins on your island → Buy bigger balloons**

Compare Steal An Egg: Steal egg → Carry to base → Hatch → Earn → Upgrade. Same rhythm, different verb.

## Why it's not a reskin
| Existing game | Its verb | Ours |
|---|---|---|
| Balloon Simulator | Float things **higher** for trophies (distance) | Float things **home** to keep them, and the flight is a risk |
| Balloons And Ropes | Physics sandbox, no goal | Collection + income + stealing |
| Steal An Egg | Carry on foot, speed gates | Lift by **weight** (a cow needs 5 balloons, a car 20, a house 200). Theft is popping balloons mid-air |
| [[08 - Idea - Roll It Home]] | Absorb everything you touch | Pick **one** target, plan the lift, defend the flight |

## Anticipation hook
Every 5 minutes a **legendary heavy object** lands on the map: golden piano, giant teddy, UFO. It needs loads of balloons, so you either save up or team up. Once it's in the air, **everyone tries to pop it**. Server-wide chaos every 5 minutes.

## The "harsh but fair" stealing
- Darts/slingshot pop balloons. When too many pop, the object falls and **anyone can grab it**.
- Things already **on your island are safe**. Only things in flight can be stolen, so you never log in to find your base robbed.
- Upgrades: tougher balloons, a shield balloon, faster float speed.

## First minute
- **0–10 s:** you have 3 balloons. A rubber duck glows nearby. Tap it, the balloons tie on, and it floats up to your island with a *ding*.
- **10–30 s:** the duck sits on your island dripping coins. A cow says "Needs 5 🎈".
- **30–60 s:** you buy 2 more balloons and lift the cow. Someone pops one on the way up and it wobbles, but you make it.
- **5 min:** the first legendary drops. Twenty balloons are needed and the whole server is shooting at it.

## Return-tomorrow test
- **5 min:** lifting is instantly funny (floating cows) and satisfying.
- **30 min:** heavier targets, legendary races, island filling up.
- **Tomorrow:** **offline income** from your island, a **daily featured object**, and island upgrades (more display space).
- **Next week:** new zones (Farm → City → Volcano → Moon), complete the collection book.
- **Month:** seasonal objects (e.g. a December sleigh), and showing off your island to friends.

## Competitors [Evidence: Roblox public API, 30 Nov 2026]
| Game | Visits | Favourites | Liked | Playing now |
|---|---|---|---|---|
| Balloon Simulator 🎈 | 73.5M | 1.96M | 91% | **0** (last updated Feb 2026) |
| Balloons And Ropes | 50.1M | 84K | 87% | 185 |
| Balloon to VIP! (obby) | 1.4M | 147K | 80% | 0 |

**Proven demand** (125M+ visits across the balloon games), and **nobody is holding it**. The leader is abandoned. No balloon game found with stealing or a collection-that-earns layer.

## Monetisation (fair)
| Item | Who buys / why | Free still fun? |
|---|---|---|
| Balloon skins (hearts, stars, glowing) | Show-offs. Everyone sees your balloons in the sky | Yes |
| 2× balloon capacity pass | Progress-focused kids | Yes |
| Shield balloon (dev product, 1 flight) | Protecting a legendary lift | Yes, since everyone can earn shields too |
| Island themes | Collectors | Yes |
| VIP server | Friend groups | Yes |

No paid random items.

## Development
**Moderate.** Balloons = a VectorForce/buoyancy per balloon vs. object mass (Roblox physics handles it). A rope constraint for visuals. Popping = raycast darts. Island = a personal plot in the sky (teleport/elevator back down). DataStore for the collection and offline income.
**Time [Assumption]:** prototype ~1 week · MVP 3–4 weeks · release 6–8 weeks.
**Biggest risk:** physics wobble and network ownership of floating objects when several players interact.

## Scores
| Demand | Comp | Loop | Replay | Simple | Diff | Monet | Feas | **Total** |
|---|---|---|---|---|---|---|---|---|
| 13 | 12 | 14 | 11 | 9 | 8 | 8 | 6 | **81** |

## Why it could fail
- Balloon Simulator also had huge demand and **died**. Our bet [Prediction] is that the collection + offline income + stealing layer fixes that. Unproven until the D1 test.
- Popping could feel mean to little kids. Tune it: popping only works on legendaries, or only within certain zones.

## Smallest prototype (~1 week)
1. One map, ~8 objects with different weights, a balloon counter
2. Tie → float → land on your island → coins tick
3. Darts that pop balloons; a falling object is grabbable
4. One legendary every 5 min
5. Saves + offline coins

**Watch for:** do kids immediately try to pop someone else's lift (the fun) without being told? Do they come back next day to collect island coins?

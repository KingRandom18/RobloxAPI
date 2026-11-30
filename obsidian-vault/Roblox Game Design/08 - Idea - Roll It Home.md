---
tags: [roblox, concept, recommendation]
snapshot: 2026-11-30
score: 80
---

# Idea: Roll It Home! (80/100)

Back to [[00 - Home]] · Replaces the original Roll It Up! pick in [[06 - Best Opportunity and Prototype Plan]]

## What the fresh competitor check found [Evidence: Roblox public API, 30 Nov 2026]
| Game | Launched | Visits | Favourites | Likes | Playing now |
|---|---|---|---|---|---|
| roll the world 🌎 (overzeer) | 6 Oct 2026 | 9,945,532 | 178,334 | 86% | **362** (a tracker reported an 11K peak) |
| Moving Out! (Cleanup Crew LLC) | 10 Jul 2026 | 6,145,603 | 29,466 | 85% | **22** |
| Moving House Simulator! | 6 Sep 2026 | 3,838,062 | 4,456 | 65% | **74** |

**What this means:** the rolling and moving mechanics both have **proven click-through demand** (millions of visits, mostly liked), but these games **didn't hold players**. Roll the World's loop is "grow → restart for Stars → grow again" ([Evidence], from code and wiki guides). It has no base, no offline earnings and no reason to come back tomorrow [Assumption: this is why it faded].

**So the gap isn't the mechanic. It's the retention layer.** That's exactly rules 2 and 4 in [[01 - My Design Rules]].

## Pitch
Roll a ball around the world, absorbing everything smaller than you. Then **roll it home**, where your ball unpacks and every rare thing you caught goes on display in your base and earns you money, even while you're offline.

**Genre:** growth + collection base · **Audience:** 6–13 · **USP:** the first rolling game where what you catch is *yours* permanently.

## Core loop (5 steps)
**Roll → Absorb (grow) → Roll home → Rare finds go on display and earn cash → Upgrade your ball → roll again**

## Anticipation hook (on top of the loop)
Every 5 minutes a **server-wide legendary spawn** lands somewhere on the map (golden car, giant rubber duck, UFO). Everyone races to get big enough to absorb it first. Same "the rare one might come next, I'll wait" pull as Steal An Egg's secret eggs, but you **chase** it instead of standing around.

## Why it beats Roll the World
| Roll the World | Roll It Home! |
|---|---|
| Growth is lost every restart | Rare finds are kept forever in your base |
| No offline progress | The display earns while you're away (capped at 8 h) |
| Solo feel | Server-wide legendary races + bigger players can absorb you |
| Restart is the only long goal | Fill your collection book, upgrade your base, show off rares to friends |

## First minute
- **0–10 s:** spawn as a tiny ball next to your empty base. Roll over grass and coins, *pop*, you grow.
- **10–30 s:** a sign says "Size 5 = eat cars". A glowing **rare rubber duck** sits nearby, just big enough to reach.
- **30–60 s:** absorb the duck. An arrow says "Roll it home!" Your ball unpacks at your base, the duck lands on a shelf, and it starts dripping coins.
- **5 min:** first upgrade bought. The first legendary-spawn siren goes off and everyone races.

## Return-tomorrow test
- **5 min:** growth pops feel good. First rare on your shelf.
- **30 min:** next zone (Town → City), collection gaps, legendary races.
- **Tomorrow:** offline coins waiting, plus a **daily featured rare** that only spawns that day.
- **Next week:** a full shelf row unlocks a base upgrade. Rebirth for a bigger starting ball.
- **Month:** limited seasonal rares (e.g. snowman in December), and showing off your base to friends.

## Getting absorbed (kept kid-friendly)
A bigger ball can absorb you. You **lose only the common stuff** on your ball, never your rares or your base. The rares you're carrying pop out and stay yours (they fly home). It's dramatic, but never a real loss, so there's none of Steal-a-X's "I got robbed" rage.

## Monetisation (fair)
| Item | Who buys / why | Free still fun? |
|---|---|---|
| 2× Grow gamepass | Progress-focused kids | Yes |
| Extra display shelves | Collectors who want more offline income | Yes |
| Ball skins, trails, pop effects | Show-offs | Yes (cosmetic) |
| Legendary radar (arrow to the spawn) | Competitive kids | Yes. Everyone still sees the siren and a rough area |
| VIP server | Friend groups | Yes |

No paid random items.

## Scores
| Category | Score | Why |
|---|---|---|
| Market demand | 13/15 | [Evidence] ~10M visits and 178K favourites in 8 weeks for the closest competitor |
| Competition | 11/15 | One direct competitor, now fading. Some small hole/ball games |
| Core loop | 13/15 | 5 clear steps. Physical "roll it home" payoff |
| Replayability | 12/15 | [Prediction] offline display, daily rares, collection. Unproven until tested |
| Simplicity | 9/10 | "Eat small things, bring treasures home" |
| Differentiation | 7/10 | The difference is the retention structure, not the core mechanic. Honest weakness |
| Monetisation | 8/10 | Natural, cosmetic and convenience purchases |
| Feasibility | 7/10 | Moderate. Rolling physics + base + DataStore |
| **Total** | **80** | |

## Why it could fail
- **Maybe the rolling mechanic itself gets boring**, and a base can't fix that. Roll the World's decline might be about the mechanic, not missing retention. [Unknown. The prototype must test it.]
- roll the world could add a base first. It's already live with 178K favourites.
- Physics and performance with many welded objects.

## Smallest prototype (~1 week), built to test retention, not just fun
1. One map, ~10 object types, a rolling ball, absorb-if-smaller
2. A base with **one shelf** where rares display and drip coins
3. Offline earnings (simple timestamp maths)
4. One legendary spawn every 5 min
5. Saves

**Kill / continue:** compare with Roll the World by behaviour. Do testers come back **the next day without being asked**, and check their shelf first? If next-day return is no better than a plain rolling game, the retention theory is wrong: stop.

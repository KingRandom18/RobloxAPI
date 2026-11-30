---
tags: [roblox, patterns, reference]
snapshot: 2026-11-30
---

> Back to [[00 - Home]] · Evidence: [[13 - Case Study Library]]

# Success & Failure Patterns

> ⚠️ **Reference only. Do not copy.** These games are here to learn what went well and what went wrong. Never clone one 1:1 or reskin it with a new theme. Take the *lesson*, not the game.

Distilled from `case-studies.md` (snapshot 30 Nov 2026). Every pattern names its evidence.
Use this as a **checklist on every idea**: count the success patterns it uses, and give a written mitigation for every failure pattern it's exposed to.

## Success patterns (S)
| # | Pattern | Evidence |
|---|---|---|
| S1 | **Friends are the core**, not an add-on. Natural co-op roles or social status | 99 Nights (178K, roles), Adopt Me (trading), Brookhaven, MM2 |
| S2 | **Other players make every match different**. Endless variety without new content | MM2 since 2014, CTW WW2 stable 3 yrs, RIVALS, Natural Disaster Survival since 2008 |
| S3 | **A random moment every round/minute** (role, disaster, egg, roll, weather) | MM2 roles, NDS disasters, Sol's RNG, Steal An Egg secret eggs, Grow a Garden weather |
| S4 | **Seasonal/annual events that bring lapsed players back** | Bee Swarm Beesmas (147–170K peaks), Adopt Me events, Sol's RNG × Ado collab |
| S5 | **Fair skill. No paid advantage**, device-fair matchmaking | RIVALS (94%, 98.7M fav), Fisch's recovery after removing P2W |
| S6 | **Filmable emotion**: theft, betrayal, scares, chaos, judging | SaB (kids crying when robbed), Doors entities, DTI runway, 99 Nights panic |
| S7 | **Steady update cadence** (~2–5 weeks) | RIVALS ~5 weeks, Blox Fruits meta churn, 99 Nights events |
| S8 | **Simpler version of a complex leader** | Fish It grew as Fisch declined |
| S9 | **Quality leap in a low-fi genre** | Doors (sound, animation, lighting; crossover audience) |
| S10 | **Meta churn + rare-item trading** keeps a grind fresh | Blox Fruits fruit meta, Adopt Me |
| S11 | **Theft with counterplay** (lock timers, slowed thief, return on hit) | Steal a Brainrot |
| S12 | **A clear goal with an open method** | 99 Nights (survive 99 nights, any strategy) |

## Failure patterns (F) — every idea must answer each one that applies
| # | Pattern | Evidence | Typical mitigation |
|---|---|---|---|
| F1 | **Million-player curse.** Spikes fade ~90% | MaxPower: median −90.9% of 28 games | Plan the month-2 content and the D7 loop before launch |
| F2 | **Novelty with no return reason** (high visits + high likes → ~0 playing) | Balloon Sim, Catch A Zoo, roll the world, Robong, Territory.io, Moving Out! | Offline progress, collection, daily rare, social goal (all designed **first**) |
| F3 | **Economy collapse** (dupes, inflation, power creep) | Grow a Garden dupes; PS99 power creep (−40% values) | Server-authoritative trades, dupe audits, sidegrades over power creep |
| F4 | **Complexity creep.** New players drown in systems added later | Grow a Garden menus; Piggy storyline | Keep minute-one identical to launch. New systems unlock later, never at the start |
| F5 | **Paid advantage in judged/competitive play** | DTI VIP in voting; PS99 odds | Cosmetics and convenience only |
| F6 | **Veterans stomp newbies** | Arsenal decline | Skill/level matchmaking, newbie servers, bots |
| F7 | **Exploiters/hackers** | Jailbreak hackbots; Da Hood (71%) | Server authority, sanity checks, reporting |
| F8 | **Safety/policy/IP takedown** | MeepCity (→73 playing), TTD copyright, real-world war games removed, Unrated games blocked | No unmoderated private social spaces, fictional settings, own IP, fill in age rating |
| F9 | **Bought traffic without retention** | DevForum Rage Simulator | Fix D1 before sponsoring |
| F10 | **Onboarding loss.** Half the players leave in the first 1–2 min | DevForum: fake loading screen, cluttered UI | Action within 10 s, no long loading, no text walls |
| F11 | **Frustration without fairness** lowers likes | Tower of Hell 74%, ARMAGEDDON 66% | Short rounds, instant retry, a comeback mechanic |
| F12 | **Single-influencer dependency** | Jailbreak/KreekCraft | Many small creators, built-in shareable moments |
| F13 | **Theme expiry** (memes age) | Steal a Brainrot decline | Mechanic-first. Theme as a swappable skin/season |
| F14 | **Sequel cannibalisation** | PSX (696) → PS99; GaG 2 slower than GaG | Update the original rather than restarting the audience |
| F15 | **Clone window.** Copies arrive in 2–4 weeks | Cleaning wave, SaB clones, Meccha Chameleon clones | Ship fast, update weekly, build community before copies arrive |

## How to read the signals
- **High favourites + near-zero playing** = proven demand, failed retention → **opportunity** if you can name the missing return reason.
- **Stable mid CCU for years** (CTW WW2, Bee Swarm) = a loyal niche. A smaller ceiling, but real.
- **Like % < 80%** = a frustration or fairness problem (or an intentional rage audience).
- **Likes ≠ retention**: Bubble Gum Simulator INFINITY is 97% liked and still fell ~95% from its peak.

## Audit of our current ideas (30 Nov 2026)
| Idea | Success patterns used | Biggest failure risks → mitigation |
|---|---|---|
| [[08 - Idea - Roll It Home]] | S3 legendary spawns · S6 being absorbed · S4 seasonal objects | **F2** (roll the world died) → base display + offline income + daily rare · **F15** clone window → ship fast · **F10** → rolling within 10 s |
| [[11 - Idea - Balloon Bandits]] | S3 legendary drops · S6 popping drama · **S11 theft with counterplay** (shield balloon, island safe) · S1 team lifts | **F2** (Balloon Simulator: 73.5M visits → 0) → island collection + offline · **F7** fake pops → server-side darts · **F1** → month-2 zones planned |
| [[12 - Idea - Doomsday Nations (Harsh)]] | **S2** every match different · S6 betrayal/nukes · S12 clear goal, open method · S5 no P2W | **F6** veterans stomp → ranked matchmaking + bots · **F11** harshness (ARMAGEDDON 66%) → short rounds, instant requeue, survivor wins · **F8** → fictional maps only |

**Verdict:** Balloon Bandits uses the most success patterns (4) and has the clearest "dead leader" signal. Roll It Home is close. Doomsday Nations has the best long-term retention patterns (S2) but the smallest market.

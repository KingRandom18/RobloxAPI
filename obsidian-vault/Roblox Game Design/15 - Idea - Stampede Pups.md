---
tags: [roblox, concept]
snapshot: 2026-11-30
score: 79
---

# Stampede Pups! (79/100): ❌ REJECTED

> **Rejected by me:** too repetitive, no appeal, aimed too young, a single animal, and nothing like the proven hits. Lessons are now in [[01 - My Design Rules]] (rules 5 and 9).

Back to [[00 - Home]] · Checked against [[13 - Case Study Library]] and [[14 - Success and Failure Patterns]]

## Pitch
You're a puppy. A giant herd of sheep, cows and silly animals thunders through the valley. **Run, bark and dash to steer them into your team's pen**, and steal the golden ones from the other team's herd.

**Audience:** 6–13 · **Genre:** team party / herding · **USP:** you never grab anything. You steer a whole crowd **by where you run**. A new core action on Roblox [Evidence: no Roblox herding game found, 30 Nov 2026].

## Core loop (4 steps)
**Round starts (herd arrives) → Herd animals into your team's pen → Score coins (golden animals = big) → Unlock pups and bark powers → next round**

## The whole game in 3 rules (for a 7-year-old)
1. Animals **run away from you**. Get behind them to push them.
2. **Bark** (one button) scares nearby animals forward.
3. Animals in **your pen** score for your team. Rounds last 4 minutes.

## Anticipation hook
- Every round, **one Golden Ram** (or Rainbow Unicorn, or a Disco Cow) is somewhere in the herd. It's worth 20 normal animals, and both teams fight to steer it.
- **Thunder** makes the whole herd stampede in a random direction. Chaos and comebacks.

## Originality test
| Test | Result |
|---|---|
| 1. New core verb | ✅ Steering a crowd by position and barking. Not catching (net/lasso), carrying, stealing, rolling or lifting |
| 2. Different loop | ✅ Team rounds with a shared herd. Swap the theme back to Catch A Zoo (catch one animal → take it home → it earns) and you get a different game |
| 3. Not a self-reskin | ✅ No "bring it home and it earns" display. That loop belongs to Roll It Home and Balloon Bandits |
| 4. Own identity | ✅ Original pup characters, cartoon valley, own name |

## Lessons taken from references (not copied)
| Reference | Lesson |
|---|---|
| Murder Mystery 2 (130K, since 2014) | **Short rounds + a random special thing each round** = endless replay with little content (S3) |
| 99 Nights in the Forest (178K) | **Friends with natural roles** (one blocks the gate, one chases, one goes for the golden ram) (S1) |
| Natural Disaster Survival (since 2008) | **A random chaos event** per round (thunder stampede) is timeless (S3) |
| Catch A Zoo (9.3M visits, 489K fav → 0 playing) | Kids love animal-gathering, but **a solo collection with no reason to return died**. So we build on team rounds instead (F2) |
| Arsenal (decline) | **Newbies get stomped by veterans.** Match by level, and use bots (F6) |

## First minute
- **0–10 s:** you're a puppy at the edge of a valley. Sheep wander in front of you. You run toward them and they scatter away. You instantly get it.
- **10–30 s:** an arrow points to your team's glowing pen. You chase three sheep in, and *+3* pops up.
- **30–60 s:** you bark and a whole group bolts the right way. Then the Golden Ram appears with a sparkle trail, and everyone runs for it.
- **5 min:** round over. Your team wins and you unlock a new pup (a fast corgi or a loud husky).

## Return-tomorrow test
- **5 min:** herding is instantly funny (animals panic and bump into each other).
- **30 min:** different teammates and herds every round, chasing goldens, unlocking pups.
- **Tomorrow:** a **daily herd** (Dino Day, Penguin Day, Mixed Chaos), a daily golden-animal challenge, and a pup collection.
- **Next week:** pup levels (cosmetic tricks), new valleys (snow, desert, candy land) and ranked team ladders.
- **Month:** seasonal herds (reindeer in December, bunnies at Easter) (S4).

## Pup powers (sidegrades, not upgrades)
Each pup has one ability with a cooldown. **None is just "stronger"**, so there's no pay-to-win.
- **Corgi:** speed dash · **Husky:** big bark range · **Poodle:** whistle that pulls animals toward you · **Bulldog:** blocks a gap (walls of pup)

## Pattern audit
**Success patterns used (6):** S1 friends/roles · S2 other players make every round different · S3 golden animal + random stampede · S4 seasonal herds · S6 filmable chaos (200 sheep stampeding the wrong way) · S12 clear goal, open method.

| Failure risk | Mitigation |
|---|---|
| F1/F2 spike and die | The round format + daily herds + seasonal herds are designed from day 1. Short rounds don't need new content constantly |
| F6 veterans stomp newbies | Matchmaking by level + bot pups to fill teams |
| F7 exploiters | Animals simulated on the server. Speed/teleport sanity checks |
| F10 onboarding | Running = herding. No menus before the first round |
| F11 frustration | 4-min rounds, instant next round, and losing teams still earn |
| F15 clones | Ship fast, update often, own characters |
| F5 paid advantage | Pups are sidegrades. Cosmetics only for sale |

## Pre-mortem: "3 months later, 50 players. What happened?"
1. **"Empty servers, nobody to play with"** → bots fill every team. A solo "Shepherd Trials" mode for practice.
2. **"Animals lag and rubber-band"** → cap ~120 animals, simple flocking on the server, smooth interpolation on the client.
3. **"Fun for a day, then samey"** → daily herd types, 3 valleys at launch, golden-animal variety, ranked ladder.

## Competitors & demand
- **Direct competitors:** none found on Roblox [Evidence, searches 30 Nov 2026]. Herding exists only as small itch.io/browser games.
- **Demand [Evidence + Assumption]:** animal games are proven on Roblox (Adopt Me 478K playing; Catch A Zoo 9.3M visits / 489K favourites; Animal Expedition 752 playing a month after launch), and so are team rounds (MM2). **Herding itself is unproven.** That's the main risk.

## Monetisation (fair)
| Item | Who buys / why | Free still fun? |
|---|---|---|
| Pup skins (astronaut corgi, dino husky) | Show-offs | Yes |
| Bark sounds and effects (air horn, meow) | Funny kids | Yes |
| Pen decorations and team banners | Groups | Yes |
| Early access to new pups (also unlockable by playing) | Collectors | Yes |
| VIP server | Friend groups | Yes |

## Development
**Moderate.** Key systems: flocking AI (each animal flees from nearby pups and stays with its neighbours; well-documented and simple), pen trigger zones, bark ability, round manager, team assignment + bots, DataStore for pups.
**Time [Assumption]:** prototype ~1 week · MVP 3–4 weeks · release 6–8 weeks.
**Biggest technical risk:** smooth movement for ~120 animals with 12 players. Keep the server sim simple and smooth the motion on clients.

## Scores
| Demand | Comp | Loop | Replay | Simple | Diff | Monet | Feas | **Total** |
|---|---|---|---|---|---|---|---|---|
| 10 | 13 | 14 | 13 | 9 | 9 | 6 | 5 | **79** |

## Smallest prototype (~1 week)
1. One valley, 2 pens, ~60 sheep with flee-from-pup flocking
2. Run + bark
3. 4-minute round, team scores
4. One Golden Ram per round
5. 4 players + bots

**Watch for:** do kids herd correctly within 10 seconds without being told? Do they shout plans to each other ("block the gate!")? Do they press **play again** straight away? If they don't, the herding isn't fun yet, so stop or fix the flocking feel.

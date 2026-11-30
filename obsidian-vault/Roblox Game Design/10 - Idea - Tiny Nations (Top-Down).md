---
tags: [roblox, concept, strategy]
snapshot: 2026-11-30
score: 77
status: favourite
---

# Tiny Nations: Top-Down (77/100)

Back to [[00 - Home]] · Earlier version: [[09 - More Ideas (30 Nov)#3. Tiny Nations (72/100)|Tiny Nations v1]] · Inspiration: [[02a - ARMAGEDDON Teardown]]

## Pitch
A top-down map of tiles. **Tap or drag along your border and your little citizens run out and plant flags.** Build towers to protect your land, and grow the biggest kingdom before the 10-minute round ends.

**You never see your own avatar.** It's parts, UI and NPCs, like ARMAGEDDON. It passes the freedom rule through **control** (live opponents, a changing map, acting directly on the map), not movement.

**Audience:** 7–13 · **USP:** ARMAGEDDON's "I control a country" feeling with only 4 concepts to learn, and a map full of little NPCs so it feels alive, not like a spreadsheet.

## What changed from v1 (simplified)
| v1 | v2 (top-down) |
|---|---|
| Troops you command | **No troops to manage.** Tap/drag tiles and NPC citizens claim them automatically |
| 3+ building types plus attacks | **3 buildings total**, each with one job |
| 12-min rounds | **10-min rounds** with a big finale |
| Avatar on a map | **No avatar.** Parts + UI + NPCs only (pan/pinch-zoom camera) |

No troops and no avatar means no army micro-management, no character networking, and much less to build for a solo dev.

## Core loop (4 steps)
**Tap/drag to claim land → Your land makes coins → Build (Tower / Cannon / Gold Mine) → Push into enemy land → claim more**

## The whole game in 5 rules (what a 7-year-old needs to know)
1. **Tap (or drag along) tiles next to your land.** A citizen runs out and plants your flag. Empty land takes 1 s, enemy land takes 3 s.
2. **Every tile you own gives coins.**
3. **Tower 🛡️:** enemies can't claim tiles near it. Their citizens get scared off and run home.
4. **Cannon 💣:** automatically shoots the nearest enemy tower until it breaks.
5. **Gold Mine 💰:** doubles coins from the tiles around it.

That's it. No other currencies, menus or resources. Building = tap your tile, then tap one of 3 big icons that pop up **on the map**. A builder NPC walks over and builds it.

## Anticipation hook (on top of the loop)
- Every 2 minutes a **supply crate** parachutes into no-man's land: Mega Tower, Fast Flags (double claim speed), a Golden Cannon. Whoever claims the crate's tile first gets it, so everyone expands toward it.
- **Golden Hour (last 60 s):** every tile is worth 2× and crates rain down. Big swings, big comebacks, a dramatic finish.

## Fairness for little kids
- **Never knocked out:** lose your castle and you respawn as a **rebel** in a free corner with 3 tiles and a 30-second shield.
- **Bots** fill servers so there's always someone to play against, and they're easy to beat for new players.
- Biggest kingdom wins the crown. Everyone earns XP based on their best size, so losing still progresses you.

## First minute
- **0–10 s:** the camera shows your castle with a glowing ring of empty tiles around it and a pulsing finger icon. You tap one, a little citizen runs out, and the flag goes up with a *pop*.
- **10–30 s:** you drag along the border and a whole row of citizens runs out. The coin counter ticks up. A tower icon pulses: "Protect your land!"
- **30–60 s:** you place a tower and a builder NPC builds it. A neighbour's colour creeps toward you and their citizens run away from your tower. You get it.
- **5 min:** first crate drop. You race a bot's border toward it, win a Golden Cannon, and smash into a rival's land.

## Return-tomorrow test
- **5 min:** claiming feels good immediately (drag-to-paint satisfaction, citizens rushing out).
- **30 min:** different rivals every round, try new strategies, chase the crown.
- **Tomorrow:** a **daily map** (Islands, Snowy Mountains, Volcano where lava eats tiles) and a daily crown challenge.
- **Next week:** Nation Level unlocks cosmetic flags, king outfits, tile patterns, castle styles. The weekly crown leaderboard.
- **Month:** seasonal maps and limited flags. Bring friends as allied colours (team mode).

## Competitors [Evidence: Roblox public API, 30 Nov 2026]
| Game | Playing | Visits | Liked | Takeaway |
|---|---|---|---|---|
| Conquer The World WW2 | 3,888 | 336M | 81% | Territory games **keep players for years**. Complex and older audience |
| ARMAGEDDON ☢️ | 979 | 1.9M | 66% | Proves the fantasy. Too complex (~7 steps) for kids |
| Territory.io (paper.io style) | **5** | 7.0M | 79% | Painting alone gets clicks but not retention. 6-player servers, no buildings |

**Gap:** nobody combines **simple walk-to-claim** (kid-friendly, physical) with **light strategy and progression** (towers, crates, nation level) in a big shared map.

## Monetisation (no pay-to-win)
| Item | Who buys / why | Free still fun? |
|---|---|---|
| Flags, tile patterns, castle styles | Kids who want their kingdom to look cool on the map | Yes |
| Citizen skins (knights, robots, penguins) | Show-offs: your army of little NPCs looks unique | Yes |
| Claim effects (fireworks when flags go up) | Satisfaction seekers | Yes |
| Private servers with custom rules | Friend groups | Yes |
| Season pass (cosmetic track) | Regular players | Yes |

Nothing that makes you stronger in a round.

## Development
**Difficulty: Moderate** (was Difficult with troops).
- **Systems:** fixed top-down camera with pan/pinch-zoom, tile grid (e.g. 40×40 parts with server-authoritative ownership), tap/drag claim queue, coin tick, 3 buildings, crate spawner, round manager, cosmetic NPC citizens (client-side only, simple walk-to-tile animation, so no server cost), simple bots, DataStore (XP, cosmetics).
- **Assets:** tiles, 3 buildings, castle, crate, 1 citizen NPC model. All low-poly.
- **Time [Assumption: solo dev comfortable with Luau]:** prototype ~1 week · MVP 3–4 weeks · release 6–8 weeks.
- **Biggest risk:** balancing (do towers make defence too strong?), and bots must feel alive.

## Scores
| Demand | Comp | Loop | Replay | Simple | Diff | Monet | Feas | **Total** |
|---|---|---|---|---|---|---|---|---|
| 9 | 11 | 13 | 14 | 9 | 8 | 7 | 6 | **77** |

## Why it could fail
- Territory games may stay a **smaller, older niche** no matter how simple (CTW WW2's ~3.9K is the ceiling seen so far).
- It turns into "Territory.io with buildings" if rounds feel the same. Daily maps and crates must create variety.
- Bots that feel dumb make empty servers feel dead.
- **No avatar is a known trade-off:** most of Roblox's audience expects their character. ARMAGEDDON's ~1K CCU partly reflects that. The NPC citizens are there to make the map feel alive and compensate.

## Smallest prototype (~1 week)
1. One 30×30 grid map, top-down camera, 4 players + 3 bots
2. Tap/drag-to-claim (neutral 1 s, enemy 3 s), adjacency rule. Citizens can be simple coloured blocks for now
3. Coins per tile
4. **Tower only** (no cannon or mine yet)
5. 10-minute round, biggest wins

**Watch for:** do kids understand tapping/dragging to claim within 10 seconds without being told? Do they place a tower on their own? Do they immediately want **another round**? If they don't ask for another round, the core isn't fun yet.

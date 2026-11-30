---
tags: [roblox, game-design, rules]
---

# My Design Rules

Back to [[00 - Home]]

## 1. Avoid saturated clone markets
"+1", "throw for pets", "steal a ___" and egg hatchers are the most popular formats, and that's exactly the problem. You aren't competing with 2–5 games. You're competing with **thousands**, and the leaders have teams, budgets and YouTuber deals.
> Evidence: new "steal a" clones launch daily, and the Steal a Brainrot devs have filed at least 4 lawsuits against imitators. Kotaku: Steal-a-X clones are crowding the charts.

## 2. Very simple core loop: the 4–5 step rule
The loop must be 4–5 steps. More than that is too complicated for today's young players.

**Loop length decides the audience:**
| Loop steps | Who it's for | Audience size |
|---|---|---|
| 4–5 | Under 13 (Roblox's core) | Largest |
| 6–7 | Fine-ish, but skews 16+ | Much smaller. ARMAGEDDON's ~1K CCU is an example ([[02a - ARMAGEDDON Teardown]]) |
| 8+ | Niche hardcore | Tiny |

A longer loop isn't wrong. It's a deliberate choice of a smaller, older market.
- **Grow a Garden:** Buy seeds → Plant → Collect → Sell → Buy better seeds
- **Throwing sims:** Train → Throw → Make money → Upgrade
- **Events sit on top of the loop**, never inside it. Grow a Garden's weather and Steal An Egg's egg resets don't change the loop. They're *incentives*: "a rare one might spawn next, I'll just wait." That keeps players in far longer than they intended.

## 3. Give the player freedom
99% of Roblox lets you move around. When a game breaks that, players get uncomfortable and leave.
- ❌ *Start an AI Company*: you just use a monitor and open gifts. No movement, so it failed.
- ✅ *ARMAGEDDON ☢️ Nuclear World War*: you can't walk, but you control a whole country and its troops. That's a different genre, and the **control** replaces the movement. See [[02a - ARMAGEDDON Teardown]].

## 4. Replayable
Rounds, offline earnings and unlocks. **What pushes a Roblox game isn't how long someone plays, it's whether they come back tomorrow.**

## 5. Simplicity, for ALL ages
Anyone should understand it within seconds of playing, from young kids to teens and adults. **But it must appeal to everyone, not just 7-year-olds.** Nothing babyish, and real choices and mastery.
> Lesson from my own game: players had to use a computer to order supplies. Most reached that stage, ran out of supplies and left. Never put a supply chain or menu between the player and the fun.

## 6. Monetisation
It should be good, but the game has to be fun enough that it doesn't look like a cash grab. Ask: *"If I were a player, what would I want or need to progress faster, get a rare item, or look cool?"*
- Paid random items (paid eggs, spins) must list every outcome with real odds, and you must use PolicyService to block them for restricted users (e.g. under-18s in the UK and Brazil). Prefer transparent purchases.

## 7. Feasible solo
Build a playable prototype in ≤2 weeks and test the core mechanic before building a big game.

## 8. Proven loops yes, reskins no
Using a proven core loop with **real tweaks** is fine, because the proven loops work. What's banned is the saturated formula games: "Throw a ___", "Grow a ___", "Steal a ___" with a new theme. There are thousands of those. Reference games are only for learning what went well and what went wrong, never for copying 1:1. **Swap test:** if the only change is the theme or name, it's a reskin.

## 9. Feel like the hits, with lots of creatures
New ideas should feel like the proven hits (Steal An Egg, Grow a Garden: collect → earn → upgrade, rare spawns, social tension) but with a new core action. Pets/creatures are good **when there are lots of different ones**. Never build a game around a single animal.

## 10. Title of 5 words max that says what you do
You should understand the game instantly from the name: **verb + thing**.
- ✅ "Run a Hot Chocolate Stand" · "Grow a Garden" · "Steal an Egg"
- ❌ "Puppy Stampede and Roundup" (long, complicated) · "Balloon Bandits" (short, but doesn't say what you do)
**Test:** would someone who's never seen the game guess the core action from the title alone?

**Exception: brand word + explainer** (why ARMAGEDDON ☢️ Nuclear World War works):
1. **The one word is the whole fantasy.** "Armageddon" = the end of the world, so you instantly know it's about destroying everything.
2. **The emoji and subtitle explain the rest.** ☢️ = nukes, and "Nuclear World War" (3 words) says exactly what you do.
3. **It suits older genres.** Strategy, shooters, horror and competitive games often use a punchy one-word brand because it feels serious and memorable: DOORS, RIVALS, Jailbreak, Arsenal, Piggy.
4. **It's easy to say and search**, which matters for YouTube/TikTok titles and word of mouth.

**Use it only when** the single word *is* the fantasy **and** a subtitle of 5 words max or an emoji explains the action. For casual/sim games, stick to verb + thing.
- Example for our strategy idea: **DOOMSDAY ☢️ Nuke Your Neighbours**

## 11. Pitch in 10 words or fewer
**Sweet spot: 5–10 words.** 11–14 → simplify. 15+ → too complicated. Every hit fits in 10:
| Game | One-line pitch | Words |
|---|---|---|
| Natural Disaster Survival | Survive random disasters | 3 |
| Sol's RNG | Roll for rare auras | 4 |
| Grow a Garden | Plant seeds, harvest, sell, buy better seeds | 7 |
| ARMAGEDDON | Grow your nation, build nukes, destroy rivals | 7 |
| Murder Mystery 2 | One murderer, one sheriff, everyone else survives | 7 |
| 99 Nights in the Forest | Survive 99 nights in a forest with friends | 8 |
| Steal An Egg | Steal eggs, hatch pets, pets earn cash, get faster | 9 |
| Steal a Brainrot | Buy or steal brainrots, they earn cash, defend your base | 10 |

## 12. The activity itself must be fun
Would most people *want* to do it even with no rewards?
- ✅ War and nukes (ARMAGEDDON), a garden that grows in seconds (Grow a Garden), stealing, getting rare stuff, beating other players, scary survival
- ❌ Flying a kite, herding, delivering papers: not everyone wants to do those
- A normal activity only works if it's **exaggerated into a fantasy**

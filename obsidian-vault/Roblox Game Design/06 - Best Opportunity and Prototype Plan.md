---
tags: [roblox, recommendation, prototype]
---

# Best Opportunity & Prototype Plan

Back to [[00 - Home]] · Full concept: [[05 - Shortlist and Top 5 Concepts]]

> **Update 30 Nov 2026:** a fresh competitor check found *roll the world 🌎* (launched 6 Oct, ~10M visits, now 362 playing) and two Roblox moving games that also faded. The pick has been revised to [[08 - Idea - Roll It Home]], which adds the missing retention layer.

## Recommendation: Roll It Up!

**Why this one:**
1. **Demand [Evidence + Assumption]:** "get bigger" fantasies are proven (size sims, .io games, Katamari on Steam/console). Roblox has only small rolling games.
2. **Competition:** no big player found. You'd be early, not the 1,001st clone.
3. **Rules check (all 7 pass):** 4-step loop ✅ · random event hook ✅ · full movement ✅ · rounds + offline + collection ✅ · a 7-year-old gets "eat smaller things, grow" ✅ · fair cosmetic/convenience monetisation ✅ · prototype in about a week ✅
4. **Virality:** a 10-second clip explains itself.
5. **Platform fit:** a run-based loop with a collection book and daily rare spawns supports the 28-day retention signal Roblox now rewards.

**Honest risks:** it could get shallow after the first hour; physics performance; it'll be copied if it hits. Speed and polish are your moat, so ship fast and update weekly.

**Backup:** [[05 - Shortlist and Top 5 Concepts#2. Moving Day (76/100)|Moving Day]], if testers want friends and chaos more than solo growth.

## Smallest viable prototype (build this first, ~1 week)
Only these things:
1. One flat park map with ~10 object types in 3 sizes
2. A rolling ball controller
3. Absorb rule: `if object.Size < ball.Size then weld + grow`
4. A size number on screen and a pop sound + particle when you absorb
5. One "cash in" pad that turns size into coins
6. One upgrade: starting size

**Not in the prototype:** saves, shop UI polish, events, PvP, zones, monetisation.

## Playtest (with kids in the target age, with a parent/guardian present; collect no personal data)
**They should understand without being told:** how to move, that touching small things makes you bigger, that big things need you to be bigger.

**Watch for (behaviour, not opinions):**
- Do they absorb something in the first 10 seconds?
- Do they play a 2nd and 3rd run **without being asked**?
- Do they ask "can I eat that house?"
- Can they explain the game in one sentence?
- Do they ask to play again the next day?

**Continue if:** most testers voluntarily repeat 3+ runs and some ask to play again. Then build the MVP and compare D1/D7 against Roblox's similar-game benchmarks in Creator Analytics.
**Abandon or redesign if:** they stop after 1–2 runs, or get confused about why they can't absorb things (fix with a clearer size UI first; abandon if it still fails).

## Then: MVP to-do
- [ ] DataStore saves (coins, upgrades, collection)
- [ ] 2nd zone (Town) with a size gate
- [ ] Golden Rush event every 5 min
- [ ] Collection book
- [ ] Rebirth
- [ ] 2× Size gamepass + 3 skins
- [ ] Thumbnail + icon (giant ball made of cars rolling over a town)

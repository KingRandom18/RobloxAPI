---
tags: [roblox, concepts, scoring]
---

# Shortlist & Top 5 Concepts

Back to [[00 - Home]] · Rules: [[01 - My Design Rules]] · Data: [[02 - Market Research Nov 2026]]

Scoring: Demand 15 · Competition 15 · Loop 15 · Replay 15 · Simplicity 10 · Differentiation 10 · Monetisation 10 · Feasibility 10.
**Scores are judgements.** Demand and competition are partly evidence-based. Loop, replay and fun are predictions until they're playtested.

## Opportunity shortlist (10)

| # | Concept | Method | Score | One-line verdict |
|---|---|---|---|---|
| 1 | **Roll It Up!** (roll & absorb) | Mechanic transfer + gap | **79** | Best mix of demand, low competition, virality and feasibility |
| 2 | **Moving Day** (co-op physics carry) | Mechanic transfer + underserved kids' version | **76** | Best friend and clip game. Physics is the risk |
| 3 | **Dig & Defend** | Genre combo | **73** | Fresh tension. Bigger build |
| 4 | **Storm Chasers** | Real-world activity | **71** | Huge clip potential. Competitor check still needed |
| 5 | **Horde Hero** (survivors-like) | Mechanic transfer | **70** | Wide-open niche, but demand is unproven on Roblox |
| 6 | Treasure Tides (metal detecting + tide events) | Real-world | 64 | Easy to build, but Desert/Beach Detectors exist. Weak differentiation |
| 7 | Little Campers (99 Nights-style for younger kids, 10-min rounds) | Competitor improvement | 63 | Real gap, but the leader is strong and still growing |
| 8 | Crew Boat Fishing | Underserved sub-niche | 60 | Fishing is too crowded |
| 9 | Hoop Arcade (casual basketball) | Underserved market | 58 | Demand is real, but netcode and skill are hard solo |
| 10 | Shop Rush (supermarket without supply menus) | Mechanic transfer | 55 | Store tycoons are saturated |

**Rejected outright:** Steal-a-X variants (no differentiation, clone flood) · prop hunt (the Meccha Chameleon wave already happened) · cleaning (2026 wave, late) · +1/size sims · egg hatchers as the main loop.

---

## 1. Roll It Up! (79/100)

**Pitch:** Roll a ball around a town, absorb everything smaller than you, and grow until you can swallow houses, other players, then the whole town.
**Genre:** Growth / physics sandbox, with light PvP · **Audience:** 6–13 · **USP:** the most satisfying size fantasy on Roblox, with actual movement (unlike "+1 size" sims where you stand still).

### Core loop (4 steps)
**Roll → Absorb stuff (grow) → Cash in your size at the Drain → Upgrade (start size, speed, magnet) → Roll again, bigger.**

### First minute
- **0–10 s:** you spawn as a small ball in a park full of tiny items (coins, flowers, toy blocks). Moving = rolling. You absorb something immediately, hear a *pop*, and grow.
- **10–30 s:** a ring on the ground says "Size 5 to eat cars 🚗". You can see the cars right there.
- **30–60 s:** you hit size 5 and eat your first car (big pop, screen shake). An arrow points to the glowing Drain: "Cash in!" You get a burst of coins.
- **5 min:** first upgrade bought. You've seen a bigger player eat a house, so now you want that. A "Meteor Shower" event drops rare golden objects.

### Freedom & interaction
Free roaming in a destructible-feeling town. Objects stick to your ball visually. Players can absorb **smaller players' balls** (they don't lose progress, just the current run's size, so there's no harsh theft).

### Progression
- Upgrades: starting size, speed, absorb magnet radius, size multiplier
- **Zones:** Park → Town → City → Space (each needs a starting size)
- **Collection book:** absorb one of every object type. Rare/golden variants give pet-free rarity hunting
- **Prestige:** "Rebirth" resets upgrades for a permanent multiplier and a new ball skin

### Random events (on top of the loop)
Every ~5 min, one of: Golden Rush (gold objects spawn), Giant Mode (everyone 2×), a Boss Ball (a server-wide NPC ball everyone tries to eat). Same anticipation hook as Steal An Egg's secret eggs.

### Return-tomorrow test
- **5 min:** growth feels good immediately
- **30 min:** next zone unlock and collection gaps
- **Tomorrow:** offline "absorbing" earns coins (capped at 8 h), plus a daily rare object spawn
- **Next week:** new zone, prestige skins, collection completion
- **Month:** weekly limited-time objects (seasonal), leaderboards (biggest ball this week)

### Competition
Small rolling/ball-eating games exist (a mushroom-to-castle roller, ball-eating "GetBig" games, a Snake-style ball). **No large one found** [Evidence: searches found none with notable player counts]. Size/grow sims are popular, but they're stationary. The gap is **movement plus big physical payoff**.

### Monetisation
| Item | Who buys | Why | Free still fun? |
|---|---|---|---|
| 2× Size gamepass | Progress-focused kids | Faster growth | Yes |
| Ball skins / trails / pop effects | Show-offs | Looking cool when eating others | Yes (cosmetic) |
| Bigger magnet | Convenience buyers | Less steering | Yes |
| VIP server | Friend groups | Private town | Yes |
| "Start bigger" dev product | Impatient players | Skip early size | Yes |

No paid random items needed.

### Development
**Moderate.** Key systems: ball controller (BodyVelocity/LinearVelocity on a sphere), absorb check (size comparison on touch), visual welding of absorbed items (cap at ~50 visible and fake the rest by scaling), object respawn, DataStore saves, a simple shop UI.
**Assets:** ~30 object types for zone 1, using free/low-poly packs. **Risk:** physics and performance with many welded parts. Mitigate with client-side visuals and a server-side size number.
**Time (solo, comfortable with Luau) [Assumption]:** prototype 4–7 days · MVP (1 zone, shop, saves) 3–4 weeks · release (2 zones, events, rebirth) 6–8 weeks · first update +3 weeks.

### Virality
A 10-second clip of a tiny ball → eats a car → eats a house → eats a player makes sense with **no explanation**. Thumbnail: a giant ball made of cars and houses rolling over a town.

### Could fail because
The loop might feel shallow after an hour [Prediction]; physics jank; easy for others to clone once it's visible. **Validate:** do testers voluntarily play 3+ runs, and do they come back the next day?

---

## 2. Moving Day (76/100)

**Pitch:** You and your friends are movers. Grab every couch, TV and fish tank, and get them into the truck before the timer runs out. Don't break anything!
**Genre:** Co-op physics party · **Audience:** 7–14, groups of friends · **USP:** the chaos of R.E.P.O.-style physics carrying without horror. Kid-friendly and slapstick.

**Core loop (5 steps):** Pick a job → Grab furniture → Carry it to the truck (team up on heavy items) → Get paid (less for breakages) → Upgrade (dolly, strength, bigger truck, new houses).

**First minute:** spawn on a driveway → arrow to the house → pick up a lamp (one button) → drop it in the truck → "+$10!" → a big sofa says "Needs 2 players" (prompts teamwork) → after a 3-min round, see payout and a shop.
**Freedom:** fully physical. Throwing items into the truck is allowed (and risky).
**Progression:** houses get bigger and weirder (mansion, haunted-but-funny castle, zoo with animals that wander off). Tools: dolly, rope, trampoline.
**Random events:** "Fragile delivery" (antique vase worth 10×), the client shows up early (timer halves), surprise pet that runs away.
**Return-tomorrow:** daily special job, new house unlocks, cosmetics, playing with friends. Rounds make it naturally replayable.
**Competition:** R.E.P.O./Lethal Company clones are horror and target older kids [Evidence]. Kid-friendly moving games: no big ones found [Assumption, check before building].
**Monetisation:** cosmetic uniforms/trucks, Super Dolly gamepass, VIP servers, extra round-time dev product.
**Dev:** **Moderate-Difficult.** Network ownership of physics props is the main risk (who owns the sofa when two players hold it). Prototype ~1 week, MVP 4–5 weeks.
**Could fail because:** it needs friends (solo players drop off), and physics bugs. **Validate:** does a solo player still have fun (add NPC helper)?

---

## 3. Dig & Defend (73/100)

**Pitch:** Dig deep for treasure, but every few minutes monsters attack your base on the surface. Rush up and defend it, then dig deeper.
**Core loop (5):** Dig down → Collect ore → Carry it back up → Buy/upgrade (drill, turrets) → Survive the wave → dig deeper.
**Hook:** greed vs danger. "One more ore before the wave..." The wave timer is the anticipation hook, and it's skill-based, not just waiting.
**Competition:** digging (DIG, Dig It) and tower defence both exist separately. The combo is uncommon [Assumption].
**Monetisation:** drill skins, auto-turret pass, ore magnet, extra backpack.
**Dev:** **Difficult** (diggable terrain via a voxel grid, wave AI, turrets). Prototype ~2 weeks. **Simplicity risk:** two modes (digging + defending) is harder for 7-year-olds. Keep defence to "stand near a turret, it auto-fires; you can tap to upgrade it".

---

## 4. Storm Chasers (71/100)

**Pitch:** When the siren sounds, race toward the tornado and grab the loot it flings out, without getting sucked in.
**Core loop (5):** Siren → Chase the storm → Catch flying loot → Sell → Upgrade (faster vehicle, bigger net, storm shield).
**Hook:** the storm *is* the spawn event. It's Steal An Egg's reset anticipation turned into a physical chase. Rare storms (fire tornado, candy tornado) drop rare loot.
**Freedom:** open map, vehicles, and getting sucked up is funny (great clips).
**⚠️ Unverified:** I didn't research existing Roblox storm/tornado games. Check the competition before going further.
**Dev:** **Moderate** (tornado movement + item flinging is simple CFrame math. Vehicles use the Roblox jeep kit).
**Could fail because:** there's downtime between storms. Fill it with collectible debris and side tasks.

---

## 5. Horde Hero (70/100)

**Pitch:** Walk, and your hero attacks automatically. Survive 10 minutes of growing monster hordes and pick a new power every level.
**Core loop (4):** Move & dodge → Collect XP gems → Pick 1 of 3 powers → Survive/die → unlock heroes and permanent upgrades.
**Why it fits:** one decision at a time (pick 1 of 3) gives mastery without menus. Rounds make it highly replayable. Proven on Steam (Vampire Survivors and many clones).
**Competition:** very low on Roblox (Robong, plus one UK-funded project in development) [Evidence]. **Demand on Roblox is unproven.** Low competition might mean low demand (principle 5).
**Dev:** **Difficult.** Hundreds of enemies need client-side simulation and server validation. Prototype ~2 weeks.
**Could fail because:** Roblox kids may prefer sandbox to arena, and it plays more like a mobile game than a Roblox one.

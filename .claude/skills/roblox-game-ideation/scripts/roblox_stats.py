#!/usr/bin/env python3
"""Live stats for Roblox games from public endpoints.

Usage: python3 roblox_stats.py <placeId> [placeId ...]
Needs network access to www.roblox.com and games.roblox.com.
Prints: placeId | name | creator | playing now | visits | favourites | like % | created | updated
"playing" is a single moment, not a monthly average: use RoStats/Statroblox for averages.
"""
import json, re, sys, time, urllib.request

def get(url):
    for _ in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            return urllib.request.urlopen(req, timeout=20).read().decode()
        except Exception:
            time.sleep(1)
    return ""

def main(place_ids):
    for pid in place_ids:
        m = re.search(r'data-universe-id="(\d+)"', get(f"https://www.roblox.com/games/{pid}"))
        if not m:
            print(f"{pid} | not found"); continue
        uid = m.group(1)
        try:
            g = json.loads(get(f"https://games.roblox.com/v1/games?universeIds={uid}"))["data"][0]
            v = json.loads(get(f"https://games.roblox.com/v1/games/votes?universeIds={uid}"))["data"][0]
        except Exception as e:
            print(f"{pid} | error {e}"); continue
        if str(g["rootPlaceId"]) != str(pid):
            # the page showed a featured game instead of this one
            print(f"{pid} | page resolved to another game ({g['name']}); check the ID"); continue
        up, down = v["upVotes"], v["downVotes"]
        like = round(100 * up / max(1, up + down))
        print(f"{pid} | {g['name']} | {g['creator']['name']} | playing {g['playing']:,} | "
              f"visits {g['visits']:,} | fav {g['favoritedCount']:,} | like {like}% | "
              f"created {g['created'][:10]} | updated {g['updated'][:10]}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(1)
    main(sys.argv[1:])

"""Posts from public Telegram channels as JSON lines. No Telegram account or API keys.

    export APIFY_TOKEN=...            # https://console.apify.com/settings/integrations
    python3 posts.py durov telegram --max 50
    python3 posts.py durov --search TON --search privacy
"""
import argparse, json
from apify_run import run_actor

ACTOR = "picdev~telegram-channel-scraper-posts-monitor"

p = argparse.ArgumentParser()
p.add_argument("channels", nargs="+", help="channel usernames or t.me links")
p.add_argument("--max", type=int, default=100, help="posts per channel")
p.add_argument("--search", action="append", default=[], help="keyword, searches the whole channel history")
p.add_argument("--days", type=int, help="posted within N days")
a = p.parse_args()

run_input = {"channels": a.channels, "maxPostsPerChannel": a.max}
if a.search:
    run_input["keywords"] = a.search
if a.days:
    run_input["postedWithinDays"] = a.days

for post in run_actor(ACTOR, run_input):
    print(json.dumps(post, ensure_ascii=False))

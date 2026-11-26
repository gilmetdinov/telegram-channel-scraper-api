"""Telegram channel monitor: send only the posts published since the last run to a webhook.

Works with Slack and Discord incoming webhooks, or any endpoint that accepts JSON.
Put it in cron (or use an Apify schedule) and you have a channel-to-Slack feed.

    export APIFY_TOKEN=...
    export WEBHOOK_URL=https://hooks.slack.com/services/...
    python3 monitor_to_webhook.py durov telegram

The Actor remembers the last post per channel in your Apify account, so the script
keeps no state. The first run returns the latest posts; later runs return only new ones.
"""
import json, os, sys, urllib.request
from apify_run import run_actor

ACTOR = "picdev~telegram-channel-scraper-posts-monitor"

posts = run_actor(ACTOR, {
    "channels": sys.argv[1:],
    "onlyNewPosts": True,
    "monitorName": "webhook-feed",
    "maxPostsPerChannel": 50,
})

for post in sorted(posts, key=lambda x: x["date"]):
    text = (post.get("text") or f"[{post.get('mediaType')}]")[:500]
    line = f"{post.get('channelTitle') or post['channel']}: {text}\n{post['url']}"
    body = {"text": line, "content": line}  # "text" for Slack, "content" for Discord
    req = urllib.request.Request(os.environ["WEBHOOK_URL"], data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    urllib.request.urlopen(req, timeout=30).read()

print(f"{len(posts)} new posts", file=sys.stderr)

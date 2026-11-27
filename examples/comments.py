"""Comments under posts of public Telegram channels, saved to CSV. No Telegram account or API keys.

    export APIFY_TOKEN=...            # https://console.apify.com/settings/integrations
    python3 comments.py shot_shot --posts 20 --per-post 100 -o comments.csv

Comments come from the channel's linked discussion group. Channels without one return posts only.
"""
import argparse, csv, sys
from apify_run import run_actor

ACTOR = "picdev~telegram-channel-scraper-posts-monitor"
COLUMNS = ["channel", "postUrl", "commentId", "date", "author", "authorUsername", "text", "replyToCommentId", "url"]

p = argparse.ArgumentParser()
p.add_argument("channels", nargs="+", help="channel usernames or t.me links")
p.add_argument("--posts", type=int, default=20, help="latest posts per channel")
p.add_argument("--per-post", type=int, default=50, help="newest comments per post")
p.add_argument("-o", "--out", default="comments.csv")
a = p.parse_args()

run_input = {"channels": a.channels, "maxPostsPerChannel": a.posts, "includeComments": True,
             "maxCommentsPerPost": a.per_post, "includeChannelInfo": False}

posts = comments = 0
with open(a.out, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=COLUMNS, extrasaction="ignore")
    w.writeheader()
    for item in run_actor(ACTOR, run_input):
        if item.get("type") == "comment":
            w.writerow(item)
            comments += 1
        else:
            posts += 1
print(f"{posts} posts, {comments} comments -> {a.out}", file=sys.stderr)

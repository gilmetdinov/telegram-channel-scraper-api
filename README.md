# Telegram channel scraper API: posts, keyword search and a new-posts monitor

Examples in Python, Node and curl for getting posts from public Telegram channels as JSON, without a Telegram account, phone number, `api_id` or proxies. They call the [Telegram Channel Scraper](https://apify.com/picdev/telegram-channel-scraper-posts-monitor) Actor on Apify, which reads the public web preview that Telegram publishes for every public channel.

```bash
export APIFY_TOKEN=...   # https://console.apify.com/settings/integrations

python3 examples/posts.py durov telegram --max 50      # latest posts
python3 examples/posts.py durov --search TON           # keyword search over the whole history
python3 examples/monitor_to_webhook.py durov telegram  # only new posts, sent to Slack or Discord
```

Python 3.9+ or Node 18+, no packages to install.

| File | What it does |
|---|---|
| [examples/posts.py](examples/posts.py) | Latest posts, keyword search or date filter, printed as JSON lines |
| [examples/monitor_to_webhook.py](examples/monitor_to_webhook.py) | Posts published since the last run, sent to a Slack or Discord webhook |
| [examples/posts.mjs](examples/posts.mjs) | Latest posts from Node |
| [examples/curl.sh](examples/curl.sh) | One curl command |

How the public preview works and how to parse it yourself: [How to scrape a public Telegram channel without the Telegram API](https://dev.to/picdev/how-to-scrape-a-public-telegram-channel-without-the-telegram-api-4317).

## What you get for each post

```json
{
  "id": "durov/574",
  "channel": "durov",
  "channelTitle": "Pavel Durov",
  "channelSubscribers": 9870000,
  "channelVerified": true,
  "postId": 574,
  "url": "https://t.me/durov/574",
  "date": "2026-11-26T15:26:13+00:00",
  "text": "Telegram gifts are the only NFTs still alive. ...",
  "views": 254000,
  "reactionsTotal": 16770,
  "reactions": [
    { "emoji": "⭐", "customEmojiId": null, "count": 3050, "paid": true },
    { "emoji": null, "customEmojiId": "5373223594484587136", "count": 7880, "paid": false }
  ],
  "mediaType": "text",
  "photos": [],
  "videos": [],
  "links": [],
  "hashtags": [],
  "mentions": [],
  "forwardedFrom": null,
  "edited": false
}
```

Also in the record: `documents[]`, `linkPreview`, `poll`, `replyToUrl`, `author` and `matchedKeyword`. Videos come with duration and thumbnail.

## Telegram channel monitor without a bot

The usual way to follow a channel from code is a Telethon or Pyrogram userbot: you register an app, log in with a phone number, keep a session file and handle flood waits. For public channels none of that is needed.

With `onlyNewPosts: true` the Actor stores the ID of the last post it returned for each channel in your Apify account and skips everything older on the next run. Run [monitor_to_webhook.py](examples/monitor_to_webhook.py) from cron every 15 minutes, or put the Actor on an Apify schedule, and you have a feed of new posts with no state on your side. `monitorName` keeps several independent monitors apart.

## Input

| Field | Meaning |
|---|---|
| `channels` | usernames, `@names` or `t.me` links |
| `maxPostsPerChannel` | how deep to go, default 100 |
| `keywords` | search the channel's whole history for these words |
| `postedWithinDays`, `dateFrom` | date filters |
| `onlyNewPosts`, `monitorName` | monitor mode |
| `includeHtml` | add the post HTML with formatting |

## Limits

- Public channels with a username only. Private channels, invite-only chats and most groups have no public preview.
- No comments and no member lists.
- Keyword search works inside a channel, not across all of Telegram.

## Price

$1.50 per 1,000 posts. Channels that are not found cost nothing. Apify's free plan includes $5 of monthly credit, which is about 3,300 posts.

## License

MIT

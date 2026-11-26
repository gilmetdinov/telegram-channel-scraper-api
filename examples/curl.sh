#!/bin/sh
# Latest 20 posts from two public Telegram channels, as JSON.
curl -s -X POST \
  "https://api.apify.com/v2/acts/picdev~telegram-channel-scraper-posts-monitor/run-sync-get-dataset-items" \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"channels": ["durov", "https://t.me/telegram"], "maxPostsPerChannel": 20}'

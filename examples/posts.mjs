// Latest posts from public Telegram channels. Node 18+, no dependencies.
//   APIFY_TOKEN=... node posts.mjs durov telegram
const ACTOR = 'picdev~telegram-channel-scraper-posts-monitor';
const channels = process.argv.slice(2);

const res = await fetch(`https://api.apify.com/v2/acts/${ACTOR}/run-sync-get-dataset-items`, {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
    Authorization: `Bearer ${process.env.APIFY_TOKEN}`,
  },
  body: JSON.stringify({ channels: channels.length ? channels : ['telegram'], maxPostsPerChannel: 20 }),
});
if (!res.ok) throw new Error(`${res.status} ${await res.text()}`);

for (const post of await res.json()) {
  console.log(`${post.date} ${post.url} views=${post.views} reactions=${post.reactionsTotal}`);
  console.log(`  ${(post.text ?? `[${post.mediaType}]`).slice(0, 120).replace(/\n/g, ' ')}`);
}

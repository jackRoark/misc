import feedparser

url = "https://librivox.org/rss/4456"
feed = feedparser.parse(url)

# print(feed.feed)
for entry in feed.entries:
    print(entry.title, entry.link, entry.subtitle)
print(feed.keys())
print(feed.feed.keys())
print(feed.entries[0].keys())
# https://copilot.microsoft.com/chats/G2mNqsW56BaofUxt579p5
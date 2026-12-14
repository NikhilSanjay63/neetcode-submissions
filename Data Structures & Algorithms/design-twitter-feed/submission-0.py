class Twitter:

    def __init__(self):
        self.time = 0
        self.tweets = defaultdict(list)
        self.following = defaultdict(set)

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.time += 1
        self.tweets[userId].append((self.time,tweetId))

    def getNewsFeed(self, userId: int) -> List[int]:
        feed = []
        max_heap = []

        candidates = self.following[userId] | {userId}

        for uid in candidates:
            if self.tweets[uid]:
                last_idx = len(self.tweets[uid]) - 1
                timestamp, tweet_id = self.tweets[uid][last_idx]
                max_heap.append((-timestamp, tweet_id, uid, last_idx))
        
        heapq.heapify(max_heap)

        while max_heap and len(feed) < 10:
            neg_time, tweet_id, uid, idx = heapq.heappop(max_heap)
            feed.append(tweet_id)

            if idx > 0:
                prev_timestamp, prev_tweet_id = self.tweets[uid][idx - 1]
                heapq.heappush(max_heap, (-prev_timestamp,prev_tweet_id,uid,idx-1))
        
        return feed

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId != followeeId:
            self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId != followeeId:
            self.following[followerId].discard(followeeId)

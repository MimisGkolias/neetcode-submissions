class Twitter:
    def __init__(self):
        self.tweets = defaultdict(list)
        self.followersList = defaultdict(set)
        self.time = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets[userId].append([self.time, tweetId])
        self.time -= 1
    
    def getNewsFeed(self, userId: int) -> List[int]:
        res, heap = [], []
        k = 0
        self.followersList[userId].add(userId)

        for followerId in self.followersList[userId]:
            if self.tweets[followerId]:
                index = len(self.tweets[followerId]) - 1
                time, tweetId = self.tweets[followerId][index]
                heapq.heappush(heap, [time, tweetId, followerId, index - 1])
        while heap and len(res) < 10:
            time, tweetId, followerId, index = heapq.heappop(heap)
            res.append(tweetId)
            if index >= 0:
                next_time, next_tweetId = self.tweets[followerId][index]
                heapq.heappush(heap, [next_time, next_tweetId, followerId, index - 1])

        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        if followeeId != followerId:
            self.followersList[followerId].add(followeeId)
    
    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.followersList[followerId].discard(followeeId)





    # The simpler way with a global dict for the users' followers
    # def __init__(self):
    #     self.queue = deque()
    #     self.followersList = defaultdict(set)

    # def postTweet(self, userId: int, tweetId: int) -> None:
    #     self.queue.appendleft([userId, tweetId])
    
    # def getNewsFeed(self, userId: int) -> List[int]:
    #     res = []
    #     for tweet in self.queue:
    #         if len(res) == 10:
    #             break
    #         if tweet[0] == userId or tweet[0] in self.followersList[userId]:
    #             res.append(tweet[1])
        
    #     return res

    # def follow(self, followerId: int, followeeId: int) -> None:
    #     if followeeId != followerId:
    #         self.followersList[followerId].add(followeeId)
    
    # def unfollow(self, followerId: int, followeeId: int) -> None:
    #     self.followersList[followerId].discard(followeeId)





























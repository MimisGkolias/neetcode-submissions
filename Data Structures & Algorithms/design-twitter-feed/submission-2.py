class Twitter:
    def __init__(self):
        self.queue = deque()
        self.followersList = defaultdict(set)

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.queue.append([userId, tweetId])
    
    def getNewsFeed(self, userId: int) -> List[int]:
        res = []
        for tweet in reversed(self.queue):
            if len(res) == 10:
                break
            if tweet[0] == userId or tweet[0] in self.followersList[userId]:
                res.append(tweet[1])
        
        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        if followeeId != followerId:
            self.followersList[followerId].add(followeeId)
    
    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.followersList[followerId].discard(followeeId)































    # def __init__(self):
    #     self.queue = deque()
    #     self.following = defaultdict(set)

    # def postTweet(self, userId: int, tweetId: int) -> None:
    #     self.queue.appendleft([userId, tweetId])

    # def getNewsFeed(self, userId: int) -> List[int]:
    #     res = []
    #     k = 0
    #     for tweet in self.queue:
    #         if (tweet[0] in self.following[userId]  or tweet[0] == userId) and k < 10:
    #             res.append(tweet[1])
    #             k += 1
    #             if k == 10:
    #                 break
    #     return res

    # def follow(self, followerId: int, followeeId: int) -> None:
    #     if followerId == followeeId:
    #         return
    #     self.following[followerId].add(followeeId)

    # def unfollow(self, followerId: int, followeeId: int) -> None:
    #     self.following[followerId].discard(followeeId)

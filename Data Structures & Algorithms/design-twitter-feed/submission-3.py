class Twitter:
    def __init__(self):
        self.queue = deque()
        self.followersList = defaultdict(set)

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.queue.appendleft([userId, tweetId])
    
    def getNewsFeed(self, userId: int) -> List[int]:
        res = []
        for tweet in self.queue:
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

































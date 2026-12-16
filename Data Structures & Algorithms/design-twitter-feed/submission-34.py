class Twitter:

    def __init__(self):
        self.tweets = {}
        self.following = {}
        self.time = 0

    def postTweet(self, userId: int, tweetId: int) -> None:

        if userId not in self.tweets:
            self.tweets[userId] = []

        self.tweets[userId].append((self.time, tweetId))
        self.time += 1


    def getNewsFeed(self, userId: int) -> List[int]:

        feed = []

        # Add user's own tweets
        if userId in self.tweets:
            for time, tweetId in self.tweets[userId]:
                feed.append((time, tweetId))

        # Add tweets from people they follow
        if userId in self.following:
            for followee in self.following[userId]:

                if followee in self.tweets:
                    for time, tweetId in self.tweets[followee]:
                        feed.append((time, tweetId))

        # Newest tweets first
        feed.sort(reverse=True)

        result = []

        for time, tweetId in feed[:10]:
            result.append(tweetId)

        return result


    def follow(self, followerId: int, followeeId: int) -> None:

        if followerId not in self.following:
            self.following[followerId] = set()

        self.following[followerId].add(followeeId)


    def unfollow(self, followerId: int, followeeId: int) -> None:

        if followerId in self.following and followeeId in self.following[followerId]:
            self.following[followerId].remove(followeeId)
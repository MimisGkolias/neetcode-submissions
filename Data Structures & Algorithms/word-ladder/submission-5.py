class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList or beginWord == endWord:
            return 0
        
        hashMap = collections.defaultdict(list)
        queue = collections.deque([beginWord])
        visit = {beginWord}
        steps = 1 

        # Create the hashMap of wild words corresponding to whole words
        for word in wordList:
            for i in range(len(word)):
                new_word = word[:i] + "*" + word[i+1:]
                hashMap[new_word].append(word)
            
        # Perform BFS to find the shortest path
        while queue:
            for _ in range(len(queue)):
                word = queue.popleft()
                if word == endWord:
                        return steps
                for i in range(len(word)):
                    new_word = word[:i] + "*" + word[i+1:]

                    for nei in hashMap[new_word]:
                        if nei not in visit:
                            visit.add(nei)
                            queue.append(nei)
        

            steps += 1
        return 0








        # if beginWord == endWord or endWord not in wordList:
        #     return 0
        
        # wordList.append(beginWord)
        # hashMap = collections.defaultdict(list)
        # visit = {beginWord}
        # steps = 1

        # for word in wordList:
        #     for i in range(len(word)):
        #         new_word = word[:i] + '*' + word[i+1:]
        #         hashMap[new_word].append(word)
        
        # queue = collections.deque([beginWord])
        # while queue:
        #     for _ in range(len(queue)):
        #         word = queue.popleft()
        #         if word == endWord:
        #             return steps
        #         for i in range(len(word)):
        #             new_word = word[:i] + '*' + word[i+1:]
        #             for possible_word in hashMap[new_word]:
        #                 if possible_word not in visit:
        #                     queue.append(possible_word)
        #                     visit.add(possible_word)
        #     steps += 1
        # return 0
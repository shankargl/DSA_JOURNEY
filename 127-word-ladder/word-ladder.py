class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:
        q=deque()
        q.append((beginWord,1))
        seen=set(wordList)

        while q:
            val,step=q.popleft()
            if val==endWord:
                return step
            for ch in range(len(val)):
                s=list(val)
                for i in range(0,26):
                    char=chr(ord('a')+i)
                    s[ch]=char
                    word="".join(s)
                    if word in seen:
                        q.append((word,step+1))
                        seen.remove(word)

        return 0

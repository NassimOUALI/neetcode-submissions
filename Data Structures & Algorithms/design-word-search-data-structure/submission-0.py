class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False


class WordDictionary:

    def __init__(self):
        self.root = TrieNode()
        

    def addWord(self, word: str) -> None:
        curr = self.root
        for c in word:
            if c not in curr.children:
                x = TrieNode()
                curr.children.setdefault(c, TrieNode())
            curr = curr.children[c]
        curr.is_end = True

    def search(self, word: str) -> bool:
        
        def dfs(index: int, node: TrieNode) -> bool:
            curr = node
            for i in range(index, len(word)):
                ch = word[i]
                if ch == ".":
                    for child in curr.children.values():
                        if dfs(i + 1, child):
                            return True
                    return False
                curr = curr.children.get(ch)
                if curr is None:
                    return False
            return curr.is_end

        return dfs(0, self.root)

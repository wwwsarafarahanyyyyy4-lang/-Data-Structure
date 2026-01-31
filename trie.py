class TrieNode:
    def __init__(self):
        self.children = {}           
        self.is_end_of_word = False  
        self.count = 0               


class Trie:
    def __init__(self):
        self.root = TrieNode()       

    def insert(self, word):
        node = self.root
        for char in word:           
            if char not in node.children:
                node.children[char] = TrieNode()  
            node = node.children[char]
        node.is_end_of_word = True
        node.count += 1              

    def search(self, word):
        node = self.root
        for char in word:
            if char not in node.children:
                return False, 0      
            node = node.children[char]
        return node.is_end_of_word, node.count  

    def _collect_words(self, node, prefix, results):
        if node.is_end_of_word:
            results.append((prefix, node.count))  
        for char, child in node.children.items():
            self._collect_words(child, prefix + char, results) 

    def autocomplete(self, prefix):
        node = self.root
        for char in prefix:
            if char not in node.children:
                return [] 
            node = node.children[char]

        results = []
        self._collect_words(node, prefix, results)
        results.sort(key=lambda x: (-x[1], x[0]))  
        return results


if __name__ == "__main__":
    trie = Trie()

    words = [
        "data", "data", "data",
        "database",
        "structure",
        "stack",
        "string",
        "search", "search"
    ]

    for word in words:
        trie.insert(word)

    print("="*40)
    word = "data"
    found, count = trie.search(word)
    print(f"Search '{word}': Found={found}, Count={count}")
    print("="*40)

    prefix = "st"
    suggestions = trie.autocomplete(prefix)
    print(f"Autocomplete for prefix '{prefix}':")
    for w, c in suggestions:
        print(f"- {w} (Count: {c})")
    print("="*40)

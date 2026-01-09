from trie_implementation import Trie

trie = Trie()

trie.insert("hello")
print(trie.search("hello"))
print(trie.starts_with("o"))
print(trie.starts_with("he"))



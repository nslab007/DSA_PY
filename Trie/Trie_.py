
class TrieNode:
    def __init__(self):
        """
        
        We initialize a trie node with a children list as many as the character that have to be handled.
        Here, we take in account english language with 26 characters, so we initialize an Array of 26 size at None each
        
        Is_word is used to indicate if this node can be taken as an end of a word.
        """
        # english word is composed by 26 words
        self.Children: list['TrieNode'] = [None] * 26 
        self.is_word: bool = False


class Trie:
    def __init__(self):
        # root is used as top level of the Trie
        self.___root = TrieNode()


    def insert(self, s: str) -> None:
        if s is None or len(s) < 0:
            raise ValueError("Invalid input")

        current = self.___root
        for char in s:
            indexed_char_by_ascii = self.___get_index_of_word(char)
            if current.Children[indexed_char_by_ascii] is None:
                new_trie_node = TrieNode()
                current.Children[indexed_char_by_ascii] = new_trie_node
                current = new_trie_node
            else:
                current = current.Children[indexed_char_by_ascii]
        current.is_word = True



    def search(self, s: str) -> bool:
        if s is None or len(s) < 0:
            raise ValueError("Invalid input")
        
        current = self.___root
        for char in s:
            indexed_char_by_ascii = self.___get_index_of_word(char)
            if current.Children[indexed_char_by_ascii] is not None:
                current = current.Children[indexed_char_by_ascii]
            else:
                return False

        return current.is_word


    """ 
    In java it would be directly 'c' - 'a' 
    and the string parameter would be a char
    """
    def ___get_index_of_word(self, char: str) -> int:
        return ord(char) - ord('a')
        



trie = Trie()
trie.insert("cat")
trie.insert("son")
trie.insert("cab")
trie.insert("so")


print ("search of \"cat\" : ", trie.search("cat"))
print ("search of \"son\" : ", trie.search("son"))
print ("search of \"cab\" : ", trie.search("cab"))
print ("search of \"so\" : ", trie.search("so"))

print ("search of \"song\" : ", trie.search("song"))
print ("search of \"test\" : ", trie.search("test"))
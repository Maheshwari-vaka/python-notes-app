from collections import Counter
from typing import List

def top_n_frequent(words: List[str], n: int) -> List[str]:
    count = Counter(words)

    result = sorted(count.keys(), key=lambda x: (-count[x], x))

    return result[:n]

# Example
words = ['i', 'love', 'python', 'i', 'love', 'code']
n = 3

print(top_n_frequent(words, n))

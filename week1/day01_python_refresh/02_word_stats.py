from pathlib import Path

# Build the path from this script's folder, so it works from any directory
file_path = Path(__file__).parent / "data" / "sample.txt"

# 1. Read the whole file
with open(file_path) as fd:
    text = fd.read()

print("text type : ", type(text))
# 2. Split on spaces (split() with no argument also handles newlines and tabs)
words = text.split()

print(type(words))

# 3. Count each word one by one in a dict
counts = {}

for word in words:
    # Keep only letters and digits, drop special chars like . , : @ { }
    clean = ""
    for ch in word:
        if ch.isalnum():
            clean = clean + ch

    clean = clean.lower()  # "Model" and "model" are the same word

    if clean == "":  # the word was only special chars, e.g. "-"
        continue

    if clean in counts:
        counts[clean] = counts[clean] + 1
    else:
        counts[clean] = 1

# 4. Print every word and its count
for word, count in counts.items():
    print(word, count)

print("Total words:", len(words))
print("Unique words:", len(counts))

# 5. Keep only the top 20 words in a priority queue (min-heap)
# heapq keeps the SMALLEST count at queue[0], so we can quickly
# throw it out when a more frequent word comes along.
import heapq

TOP_N = 20
queue = []  # holds (count, word) pairs

for word, count in counts.items():
    if len(queue) < TOP_N:
        heapq.heappush(queue, (count, word))  # queue not full yet: just add
    elif count > queue[0][0]:
        heapq.heapreplace(queue, (count, word))  # remove smallest, add this one

# The heap is not fully sorted, so sort it (biggest count first) to print
top20 = sorted(queue, reverse=True)

print("\nTop 20 words:")
for count, word in top20:
    print(word, count)

print("\nQueue:", top20)

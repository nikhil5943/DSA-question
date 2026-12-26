arr = [1, 3, 2, 1, 3]
queries = [1, 4, 2, 3, 12]

# Pre-store
hash_arr = [0] * 13
for num in arr:
    hash_arr[num] += 1

# Fetch
for q in queries:
    print(f"{q}: {hash_arr[q]}")
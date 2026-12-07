print("=== Day 1 ===")

n = 2021
# arr = [0] * n
freq = {}
for i in range(n):
    a = input()
    # arr[i] = a
    freq[a] = freq.get(a, 0) + 1

arr = sorted(freq.items(), key = lambda v: v[1])

giz = int(arr.pop()[0])
con = int(arr.pop()[0])
app = int(arr.pop()[0])

print(f"Silver: {giz * con * app}")

gold = int(arr[0][0]) * int(arr[1][0]) * int(arr[2][0])
print(f"Gold: {gold}")

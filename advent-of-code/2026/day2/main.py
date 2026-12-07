print("=== Day 2 ===")

waypoints = "roygbv"
n = len(waypoints)
command = input()

freq = {}

def count_steps(command):
    p = 0
    count = 0
    for c in command:
        # print(c, waypoints[p])
        p = (p + 1) % n
        count += 1

        while (waypoints[p] != c):
            p = (p + 1) % n
            count += 1
    return count

for c in command:
        freq[c] = freq.get(c, 0) + 1

new_command = "r" * freq.get("r", 0)
for i in range(n-1, 0, -1):
    w = waypoints[i] * freq.get(waypoints[i], 0)
    new_command += w

print(f"Silver: {count_steps(command)}")
print(f"Gold: {count_steps(new_command)}")

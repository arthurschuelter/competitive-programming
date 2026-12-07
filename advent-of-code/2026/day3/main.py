print("=== Day 3 ===")

def readInput():
    tree_map = []
    while(True):
        try:
            line = input()
            tree_map.append(line)

        except EOFError:
            return tree_map


def countSquare(tree_map, i, j, it):
    i0, i1 = i, i+it
    j0, j1 = j, j+it
    return 1 if (1==1
        and tree_map[i0][j0] == "#"
        and tree_map[i0][j1] == "#" 
        and tree_map[i1][j0] == "#" 
        and tree_map[i1][j1] == "#") else 0


def countSquareRotated(tree_map, i, j, it):
    count = 0
    for o in range(it):
        i0, i1 = i, i+it
        j0, j1 = j, j+it
        if (1==1
            and tree_map[i0  ][j0+o] == "#" 
            and tree_map[i0+o][j1  ] == "#" 
            and tree_map[i1  ][j1-o] == "#" 
            and tree_map[i1-o][j0  ] == "#"):
                count += 1
    
    return count


def countTreesSilver(tree_map):
    count = 0
    n_i = len(tree_map)
    n_j = len(tree_map[0])

    for i in range(n_i):
        for j in range(n_j):
            if tree_map[i][j] == ".":
                continue
            for it in range(1, n_i):
                if i+it >= n_i or j+it >= n_j:
                    break
                
                count += countSquare(tree_map, i, j, it)

    return count


def countTreesGold(tree_map):
    count = 0
    n_i = len(tree_map)
    n_j = len(tree_map[0])

    for i in range(n_i):
        for j in range(n_j):
            for it in range(1, n_i):
                if i+it >= n_i or j+it >= n_j:
                    break
                
                count += countSquareRotated(tree_map, i, j, it)

    return count

tree_map = readInput()

print(f"Silver:\t{countTreesSilver(tree_map)}")
print(f"Gold:\t{countTreesGold(tree_map)}")
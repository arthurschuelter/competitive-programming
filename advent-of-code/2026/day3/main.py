
def readInput():
    tree_map = []
    while(True):
        try:
            line = input()
            tree_map.append(line)

        except EOFError:
            return tree_map


def countSquare(tree_map, i, j, it):
    return 1 if (1==1
        and tree_map[i][j] == "#"
        and tree_map[i][j+it] == "#" 
        and tree_map[i+it][j] == "#" 
        and tree_map[i+it][j+it] == "#") else 0


def countSquareRotated(tree_map, i, j, it):
    count = 0
    for o in range(it):
        if (tree_map[i][j+o] == "#" 
            and tree_map[i+o][j+it] == "#" 
            and tree_map[i+it][j+it-o] == "#" 
            and tree_map[i+it-o][j] == "#"):
                count += 1
    
    return count


def countTreesSilver(tree_map):
    count = 0
    n_i = len(tree_map)
    n_j = len(tree_map[0])

    for i in range(n_i):
        for j in range(n_j):
            # if tree_map[i][j] == ".":
            #     continue
            for it in range(1, n_i):
                if i+it >= n_i or j+it >= n_j:
                    break
                
                # count += countSquare(tree_map, i, j, it)
                count += countSquareRotated(tree_map, i, j, it)

    return count

tree_map = readInput()
print(countTreesSilver(tree_map))
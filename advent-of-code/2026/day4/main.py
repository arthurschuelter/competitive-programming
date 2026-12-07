print("=== Day 4 ===")

def readInput():
    lines = []
    while(True):
        try:
            l = input()
            lines.append(l)

        except EOFError:
            return lines


def countInstructions(word):
    for i in range(1, len(word)+1):
        res = [None] * i
        infeasible = False
        # print(f"{res} | size {i}")

        for j in range(0, len(word), i):
            chunk = word[j:j+i]
            for k in range(0, len(chunk)):
                if chunk[k] == "?":
                    continue
                
                if res[k] == None:
                    res[k] = chunk[k]
                elif res[k] != chunk[k]:
                    infeasible = True
                    break
            
            if infeasible:
                break
        
        if not infeasible:
            # print(f"command: {res}")
            return i
        
    return len(res)

lines = readInput()

# Silver Star
silverAns = 0
for i, word in enumerate(lines):
    res = countInstructions(word)
    silverAns += res
    # print(f"{i} | word: {word} \n  | res: {res}\n")

# Gold Star
longWord = ''.join(lines)
goldAns = countInstructions(longWord)

print(f"Silver:\t{silverAns}")
print(f"Gold:\t{goldAns}")
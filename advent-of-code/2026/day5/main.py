print("=== Day 5 ===")

def readInput():
    return input()

class Node():
    def __init__(self):
        self.res = 0
        self.depth = 0
        self.buttons = []
        self.children = []

    def print(self):
        print(f" | Depth: {self.depth}")
        print(f" | Buttons: {self.buttons}")
        print(f" | Children:", end=" ")
        for c in self.children:
            print(f"{c.buttons} ", end="")
        print()

def SilverMicrowave(commands):
    start = Node()
    
    for c in commands:
        commandNode = Node()
        commandNode.buttons.append(c)
        commandNode.depth = 1
        commandNode.res = 0

        start.children.append(commandNode)
    
    for c in start.children:
        for com in commands:
            commandNode = Node()
            commandNode.buttons = c.buttons + [com]
            commandNode.depth = c.depth + 1
            commandNode.res = c.res

            commandNode.print()

            c.children.append(commandNode)



    
    start.print()

    return -1

commands = readInput().replace("[", "").replace("]", "").split(" ")

silverStar = SilverMicrowave(commands)

for c in commands:
    print(f"[{c}]")

print(f"⭐ Silver: {silverStar}")
print(f"⭐ Gold:   {silverStar}")
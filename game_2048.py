#!/usr/bin/env python3
"""game_2048 - Terminal 2048 game."""
import random, sys, os

def new_board():
    b = [[0]*4 for _ in range(4)]
    add_tile(b); add_tile(b)
    return b

def add_tile(b):
    empty = [(r,c) for r in range(4) for c in range(4) if b[r][c]==0]
    if empty:
        r,c = random.choice(empty)
        b[r][c] = 4 if random.random() < 0.1 else 2

def slide(row):
    tiles = [x for x in row if x]
    merged = []
    i = 0
    while i < len(tiles):
        if i+1 < len(tiles) and tiles[i] == tiles[i+1]:
            merged.append(tiles[i]*2); i += 2
        else:
            merged.append(tiles[i]); i += 1
    return merged + [0]*(4-len(merged))

def move(b, d):
    old = [r[:] for r in b]
    if d == "left":
        for r in range(4): b[r] = slide(b[r])
    elif d == "right":
        for r in range(4): b[r] = slide(b[r][::-1])[::-1]
    elif d == "up":
        for c in range(4):
            col = slide([b[r][c] for r in range(4)])
            for r in range(4): b[r][c] = col[r]
    elif d == "down":
        for c in range(4):
            col = slide([b[r][c] for r in range(4)][::-1])[::-1]
            for r in range(4): b[r][c] = col[r]
    return b != old

def display(b):
    print("\n" + "+"*25)
    for row in b:
        print("|" + "|".join(f"{v:^5}" if v else "     " for v in row) + "|")
        print("+"*25)
    print(f"Score: {sum(sum(r) for r in b)}")

def can_move(b):
    for r in range(4):
        for c in range(4):
            if b[r][c] == 0: return True
            if c+1 < 4 and b[r][c] == b[r][c+1]: return True
            if r+1 < 4 and b[r][c] == b[r+1][c]: return True
    return False

def main():
    b = new_board()
    keys = {"w":"up","s":"down","a":"left","d":"right"}
    display(b)
    while can_move(b):
        k = input("Move (wasd/q): ").strip().lower()
        if k == "q": print("Bye!"); return
        if k in keys and move(b, keys[k]):
            add_tile(b)
        display(b)
        if any(b[r][c] == 2048 for r in range(4) for c in range(4)):
            print("🎉 You win!"); return
    print("Game over!")

if __name__ == "__main__": main()

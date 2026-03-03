'''Voting system simulation
what to build
candidates list
users vote once
show final result
concept used
dictionary for candidates and votes
set to track votes
if-else for duplicate voting
loop for voting process
Functions for vote and result display'''
dict = {}
voter = set()
candidates = {
    "Ram": 0,
    "Rupesh": 0,
    "Aditya": 0
}

def vote():
    vid = int(input("Enter your ID:"))
    if vid in voter:
        print("you are already voted:")
    else:
        name = input("Enter your name:")
        if name in candidates:
            voter.add(vid)
            candidates[name] += 1

def show_result():
    for name,vote in candidates.items():
        print(name,vote)

while True:
    choose = int(input("Enter your choice(1-3)"))

    match choose:

        case 1:
            vote()
        case 2:
            show_result()
        case 3:
            exit()
            break
    
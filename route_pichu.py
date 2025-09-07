#!/usr/local/bin/python3
#
# B551 Fall 2023
# Professor Saúl Blanco
# Do not share these assignments or their solutions outside of this class.
#
# route_pichu.py : a maze solver
#
# Submitted by : [PUT YOUR NAME AND USERNAME HERE]

import sys
import heapq
from collections import deque


# Parse the map from a given filename
def parse_map(filename):
    with open(filename, "r") as f:
        return [[char for char in line] for line in f.read().rstrip("\n").split("\n")][3:]


# Check if a row,col index pair is on the map
def valid_index(pos, n, m):
    return 0 <= pos[0] < n and 0 <= pos[1] < m


# Find the possible moves from position (row, col)
def moves(map, row, col):
    moves = ((row + 1, col), (row - 1, col), (row, col - 1), (row, col + 1))

    # Return only moves that are within the house_map and legal (i.e. go through open space ".")
    return [(idx,move) for idx, move in enumerate(moves) if valid_index(move, len(map), len(map[0])) and (map[move[0]][move[1]] in ".@") ]
# Heuristic function
def heuristic(pos):
    goal = (5,6)
    h = abs(pos[0]-goal[0]) + abs (pos[1]-goal[0])
    return h


# Perform search on the map
#
# This function MUST take a single parameter as input -- the house map --
# and return a tuple of the form (move_count, move_string), where:
# - move_count is the number of moves required to navigate from start to finish, or -1
#    if no such route exists
# - move_string is a string indicating the path, consisting of U, L, R, and D characters
#    (for up, left, right, and down)

def search(house_map):
    # Find pichu start position
    p = 10
    visited = set()
    route = {}
    path = []
    directions = ['D', 'U', 'L', 'R']

    pichu_loc = [(row_i, col_i) for col_i in range(len(house_map[0])) for row_i in range(len(house_map)) if
                 house_map[row_i][col_i] == "p"][0]
    #fringe = deque([(pichu_loc, [])])
    #fringe = deque[(pichu_loc, 0)])
    fringe = [(heuristic(pichu_loc), pichu_loc,1, [])]
    #print("fringe", fringe)

    while fringe:

        # curr_move, curr_list = fringe.popleft()
        #curr_move, curr_list = fringe.popleft()
        priority,curr_move,curr_cost, curr_list = heapq.heappop(fringe)
        #print( "queue", (curr_move, curr_list))

        if curr_move in visited:
            continue
        visited.add(curr_move)
        for  idx , move in moves(house_map, *curr_move):
            #print("moves in stack are ", move)
            if move not in visited:
                if house_map[move[0]][move[1]] == "@" :

                    curr_list = (curr_list + [directions[idx]])

                    curr_list= ''.join(curr_list)
                    #print(path)
                    return (curr_cost, curr_list)
                else:
                    g = curr_cost + 1
                    h= heuristic(move)
                    f = g + h
                    path = (curr_list + [directions[idx]])
                   #print((move,path))
                   #fringe.append((move, path))
                    heapq.heappush(fringe, (f,move,g, path))
                    #print("curr", curr_list, idx, direction)
    return(-1, "No path found")

# Main Function
if __name__ == "__main__":
    house_map = parse_map(sys.argv[1])
    print("Shhhh... quiet while I navigate!")
    solution = search(house_map)
    print("Here's the solution I found:")
    print(str(solution[0]) + " " + solution[1])

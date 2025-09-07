#!/usr/local/bin/python3
#
# B551 Fall 2023
# Professor Saúl Blanco
# Do not share these assignments or their solutions outside of this class.
#
# arrange_pichus.py : arrange agents on a grid, avoiding conflicts
#
# Submitted by : Kyaw K. Aung

import sys
import heapq

# Parse the map from a given filename
def parse_map(filename):
    with open(filename, "r") as f:
        return [[char for char in line] for line in f.read().rstrip("\n").split("\n")][3:]


# Count total # of pichus on house_map
def count_pichus(house_map):
    return sum([row.count('p') for row in house_map])


# Return a string with the house_map rendered in a human-pichuly format
def printable_house_map(house_map):
    return "\n".join(["".join(row) for row in house_map])


# Add a pichu to the house_map at the given position, and return a new house_map (doesn't change original)
def add_pichu(house_map, row, col):
    #print(type(house_map[row]))
    modified_row = list(house_map[row][0:col]) + ['p'] + list(house_map[row][col + 1:])
    return house_map[0:row] + (tuple(modified_row), ) + house_map[row + 1:]




# Get list of successors of given house_map state
def successors(house_map):
    return [add_pichu(house_map, r, c) for r in range(0, len(house_map)) for c in range(0, len(house_map[0])) if
            house_map[r][c] == '.'and check_valid(house_map, r,c)]


# check if house_map is a goal state
def is_goal(house_map, k):
    return count_pichus(house_map) == k
#  check  valid states for successor function
def check_valid(house_map, r,c):

    m,n = len(house_map), len(house_map[0])

     # check for rows
    i = c+1
    while(i < n):
         if (house_map[r][i] == 'p'):
             return False
         if (house_map[r][i] == 'X'):
            break

         i = i + 1

    j = c - 1
    while(j >= 0):
        if (house_map[r][j] == 'p'):
            return False
        if (house_map[r][j] == 'X'):
            break

        j = j - 1
   # columns check
    i = r + 1
    while(i < m ):
         if (house_map[i][c] == 'p'):
              return False
         if (house_map[i][c] == 'X'):
             break

         i = i + 1

    j = r - 1
    while(j >= 0):
        if (house_map[j][c] == 'p'):
            return False
        if (house_map[j][c] == 'X'):
            break

        j = j - 1

    # Diagonal check
    i = r + 1
    j = c + 1

    while( i <  m and j < n):
        if (house_map[i][j] == 'p'):
            return False
        if (house_map[i][j] == 'X'):
            break
        i = i+1
        j = j+1

    i = r - 1
    j = c -  1
    while( i >=0and j >= 0):
        if (house_map[i][j] == 'p'):
            return False
        if (house_map[i][j] == 'X'):
            break
        i = i-1
        j = j-1

    # Top right diagonal check
    i = r - 1
    j = c + 1
    while i >= 0 and j < n:
       if house_map[i][j] == 'p':
           return False
       if house_map[i][j] == 'X':
           break
       i -= 1
       j += 1

   # Bottom left diagonal check
    i = r + 1
    j = c - 1
    while i < m and j >= 0:
       if house_map[i][j] == 'p':
           return False
       if house_map[i][j] == 'X':
          break
       i += 1
       j -= 1

    return True
# calculate heuristic value
def heuristic(initial_house_map,k):
    return k - count_pichus(initial_house_map)


# Arrange agents on the map
#
# This function MUST take two parameters as input -- the house map and the value k --
# and return a tuple of the form (new_house_map, success), where:
# - new_house_map is a new version of the map with k agents,
# - success is True if a solution was found, and False otherwise.
#
def solve(initial_house_map, k):
    #fringe = [tuple(map(tuple, initial_house_map))]
    fringe = [(heuristic(initial_house_map,k),1, initial_house_map)]
    visited = set()
    while len(fringe) > 0:
        #(curr_move) = fringe.pop()
        (heu,curr_cost, curr_map) = heapq.heappop(fringe)
        curr_move = tuple(map(tuple, curr_map))
        if curr_move in visited:
            continue
        visited.add(curr_move)
        if is_goal(curr_move,k):
            #print("cost", curr_cost)
            return (curr_move, True)

        for new_map in successors(curr_move):
            new_map = tuple(map(tuple, new_map))
            if new_map not in visited:
                g = curr_cost + 1
                h= heuristic(new_map,k)
                f = g + h
                heapq.heappush(fringe, (f,g,new_map))


    return (None, False)
# Main Function
if __name__ == "__main__":
    house_map = parse_map(sys.argv[1])
    # This is k, the number of agents
    k = int(sys.argv[2])
    print("Starting from initial house map:\n" + printable_house_map(house_map) + "\n\nLooking for solution...\n")
    solution = solve(house_map, k)
    print("Here's what we found:")
    print(printable_house_map(solution[0]) if solution[1] else "False")

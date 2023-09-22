# assignment1

 Part 1: Navigation

    At the beginning, the program is often failing due to the fact that it was revisiting visited states again and again. This is becasue, the program did not have mechanism to remember visited and will revisit visited again. This problem is solved by introducing set fuction called visited = set().

 Steps in creating the program:
   I started with DFS as the by using stack
   Then I tested BFS with queue.
   Later priority queue
   Finally, priority queue with heuristic to achieve better result compare to three methods    that I have tested above.

Modifications.
    A few modifications are added to the program:
     - Added  house_map[move[0]][move[1]] != "X" in moves functions since it was not               provided in oroginal code which casued program not to achieve correct route in              searching the goal state @.
     - Manhattend distance is used in heuristic function to set the priority for priority          queue with the goal stat location goal(5,6) is provided in the function. Priotize to        Explore from the state closest to the goal state.
   
Alogrithm:
A* search
Rule:
 Initial state:
       The state 'p' at the corrdinate (5,0)  of the maze at the beginning.

 Goal state:
      "@" at the coordinate (5,6) of the maze.
 
Cost function:
      initial cost = 1 since we started with one explored states 'p' at location (5,0)
       cost = cost + 1

 Valid States: 
       As menthoned valid states are  positions with "." and "@".
 Scccessor Function:
       Successor function is the states which can be reached from current state.
       The agent can move U(up),D(down),L(left) and R (right)
       moves function in the program describe the agent's next valid moves.

General execution steps:
       - curr_move is dequeued based on priority using f= g+h
       - successor states will be generated
       - based on choose the state with lowest f value
       - check for goal state
       - return goal state if found


Part 2: Hide-and-seek

  At the beginning, the program is assigning agents 'p' in locations that are not valid   according to the rules.

Algorithm:

A*

Modifications

  Added utility function check_valid(house_map, r,c).
      - This function will provide correct placement of agents on the board according to            the rules provided in this problem. The function checks horizontal, vertical and            diagonal position to make sure thee is no 'p' that the agent can see. The program           break if 'X' is encountered.
        heuristic function heuristic(initial_house_map,k) is also added. But used K as              in calculating priority.
        heuristic is calculated by subtracting inttial k value  entered during the excution         of the program from number of ks currently have placed on the board. Priority queue         will choose the smallest priority value from the queue. This means we choose the            closest state to the goal state as A* algorithm suggested.

 
Rule:
 Initial state:
       Board with one 'p' at location (5,6)

 Goal state:
      placed 'p's in positions not be able to according to the rule.
      ....XXX
      .XXX...
      ....X..
      .XpX...
      .X.XpXp
      pX.p.X@
 
Cost function:
      initial cost = 1 since we started with one explored states 'p' at location (5,0)
      cost = cost + 1

 Valid States: 
       As menthoned valid states are  positions with "." and  placing an agent there is        valid confirmed by check_valid function.
 Scccessor Function:
       Successor function is the states which can be reached from current state.
       The agent can move U(up),D(down),L(left) and R (right)
       successors function in the program describe the agent's next valid moves.

General execution steps:
       - curr_move is dequeued based on priority using f= g+h
       - successor states will be generated
       - based on choose the state with lowest f value
       - check for goal state
       - return goal state if found

    Note: my output which is valid using A* is 

       ....XXX
       .XXX...
       ....X..
       .XpXp..
       .X.X.Xp
       pX.p.X@
    Yours:
       ....XXX
       .XXX...
       ....Xp.
       .X.X...
       .XpX.Xp
       pX..pX@

     


    


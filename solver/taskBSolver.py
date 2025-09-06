# -------------------------------------------------------------------
# PLEASE UPDATE THIS FILE.
# Brute force maze solver for all entrance, exit pairs
#
# __author__ = 'Yuki Himari Gunawardena'
# __copyright__ = 'Copyright 2024, RMIT University'
# -------------------------------------------------------------------


from maze.util import Coordinates
from maze.maze import Maze

from typing import List,Dict,Tuple


class bruteForceSolver():
   
    def __init__(self):
        # TODO: Implement this for task B!
        self.all_solved = False
        #path between the entrance and the exit
        self.entrance_exit_paths: Dict[Tuple[Coordinates, Coordinates],List[Coordinates]] ={}
        #used to keep track of the smallest total cost of non-overlapping paths
        self.smallest_cost = float('inf')


    def solveMaze(self, maze: Maze, entrances: List[Coordinates], exits: List[Coordinates]):
        # TODO: Implement this for task B!
        #using Depth First Search to solve
        #this function is used when there is only one entrance-exit pair
        def DFS(entrance:Coordinates, exit:Coordinates,visited: set[Coordinates]):
            stack=[(entrance,[entrance])] #stores the current Cell and the current Path

            while stack:
                currentCell, path = stack.pop() #the top of the stack which is the last element is retrieved

                if currentCell==exit: #since we've reached the exit it is solved 
                    return path #the path is returned
                
                for neighbour in maze.neighbours(currentCell): #looping through each neighbour
                    if neighbour not in visited and not maze.hasWall(currentCell,neighbour):
                        visited.add(neighbour) #add the neighbour to the visited set
                        newPath=path +[neighbour] #combines the current path with the neighbour to create a new path
                        stack.append((neighbour,newPath))
            return None #if there is no valid path found return none
        
        #this is the recursive function which is used to explore all the possible path combinations betwen entrance-exit pairs
        def DFSR(usedCells: set[Coordinates],currentPathsFound:Dict[Tuple[Coordinates, Coordinates],List[Coordinates]], currentCost: int):
            if len(currentPathsFound) == len(entrances): #all possible paths have been found
                if currentCost < self.smallest_cost:
                    self.smallest_cost = currentCost  #if the current cost is smaller than the smallest cost then make current cost the smallest cost
                    self.entrance_exit_paths = dict(currentPathsFound)
                return
            
            #get the next entrance-exit pair
            entrance = entrances[len(currentPathsFound)]
            exit = exits[len(currentPathsFound)]

            visited = set(usedCells)
            path = DFS (entrance,exit,visited)  #calling the DFS function to find the path for this entrance-exit pair
            if path:
                #calculating the path cost by summing up the edge weight between neighbouring cells along the path
                pathCost = sum(maze.edgeWeight(path[i],path[i+1]) for i in range(len(path)-1))

                #checking if any cell in the path has already been used
                if not any(cell in usedCells for cell in path):
                    for cell in path:
                        usedCells.add(cell) #adding the cells that are used into the usedCells  set
                    currentPathsFound[(entrance,exit)] = path
                    DFSR(usedCells,currentPathsFound ,currentCost + pathCost) #calls the recursive function
                    usedCells.difference_update(path) #used to properly backtrack by unmarking the cells in the path
                    del currentPathsFound[(entrance,exit)]#removing the path by backtracking

        
        used_cells = set() #initialising the used_cells set
        DFSR(used_cells,{},0) #calling the recursive search

        if self.entrance_exit_paths:
            self.all_solved = True #if paths are found set all_solved to true
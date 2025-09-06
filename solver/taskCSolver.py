# -------------------------------------------------------------------
# PLEASE UPDATE THIS FILE.
# Greedy maze solver for all entrance, exit pairs
#
# __author__ = 'Yuki Himari Gunawardena'
# __copyright__ = 'Copyright 2024, RMIT University'
# -------------------------------------------------------------------


from maze.util import Coordinates
from maze.maze import Maze
from queue import PriorityQueue

from typing import List,Dict,Tuple
import math


class greedySolver():
    
    def __init__(self):
       
        # TODO: Implement this for task C!
        self.all_solved = False
        #path between the entrance and the exit
        self.entrance_exit_paths: Dict[Tuple[Coordinates, Coordinates],List[Coordinates]] ={} #used to store the paths for each entrance exit pair
        self.counter = 0 # a unique id used to order coordinates in the priority queue since coordinates don't allow comparison
        

    def heuristic(self,a:Coordinates,b:Coordinates):
            #Using the manhattan distance as the heuristic function
            return abs(a.getRow() - b.getRow()) + abs(a.getCol() - b.getCol())

    
    def solveMaze(self, maze: Maze, entrances: List[Coordinates], exits: List[Coordinates]):
        # TODO: Implement this for task C!
        found_all = True  # Assume all paths can be found initially when starting the solving
        
        # Looping through each entrance-exit pair
        for entrance, exit in zip(entrances, exits):
            priorityCells = PriorityQueue()
            priorityCells.put((0,self.counter,entrance))  # Initializing 0 as the priority to each entrance along with self.counter as the id
            self.counter +=1


            currentCost = {cell: math.inf for cell in maze.getCoords()} #storing infinity as the cost for all the cells to initialize
            currentCost[entrance] = 0 #initialising the cost to 0 at the entrance

            cell_path = {entrance: None} #used to keep track of the path
            foundPath = False  # Used to check if the path is found or not and is set to true when a path is found

            while not priorityCells.empty():
                _,_, currentCell = priorityCells.get() #getting the current cell with the highest priority which is the lowest cost

                if currentCell == exit:
                    # Reconstruct the path from the entrance to the exit
                    path = []
                    while currentCell:
                        path.append(currentCell) #this stores the path from the exit to the entrance
                        currentCell = cell_path[currentCell]
                    path.reverse() #reversing the path to get the path from the entrance to the exit

                    self.entrance_exit_paths[(entrance, exit)] = path #storing the path
                    foundPath = True
                    break #since we have found the path break out of the loop

                for neighbour in maze.neighbours(currentCell):
                    if maze.hasWall(currentCell, neighbour): #if there is a wall between the currentCell and neighbour we skip to the next iteration
                        continue

                    newCost = currentCost[currentCell] + maze.edgeWeight(currentCell, neighbour) #updating the path cost which is the cost to reach the neighbour

                    if newCost < currentCost[neighbour]: #if the new cost is lower than any previously calculated cost to the neighbour we update it
                        currentCost[neighbour] = newCost
                        #A* cost =actual cost + heuristic
                        priority = newCost + self.heuristic(neighbour, exit)
                        priorityCells.put((priority,self.counter, neighbour)) #store the neighbour and the priority into the priority queue
                        self.counter +=1
                        cell_path[neighbour] = currentCell

            # Check if no path was found for this entrance-exit pair 
            if not foundPath:
                found_all = False #if no path was found return false
        
        self.all_solved = found_all
        return found_all


        



   
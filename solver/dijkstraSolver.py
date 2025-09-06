# -------------------------------------------------------------------
# PLEASE UPDATE THIS FILE.
# Dijkstra's maze solver.
#
# __author__ =  'Yuki Himari Gunawardena'
# __copyright__ = 'Copyright 2024, RMIT University'
# -------------------------------------------------------------------

from maze.util import Coordinates
from maze.maze import Maze
from queue import PriorityQueue # importing the priority queue from the queue module
import math #importing the math module to use infinity
from typing import List


class DijkstraSolver():

    def __init__(self):
        # TODO: Implement this for task A!
        self.cell_Queue = PriorityQueue()
        self.cell_distances = {} #a dictionary used to store the distances of each cell
        self.previous_cells = {} #a dictionary to keep track of the previous cells to each cell

        #using the same variables from recurBackMazeSolver
        # self.m_solverPath: Set of cells that the solver visited.  This does include backtracking.
        self.m_solverPath: List[Coordinates] = list()
        # self.m_cellsExplored: Number of cells explored during the solving process.  Does not include backtracking.
        self.m_cellsExplored = 0 
        # self.m_entranceUsed: Entrance used to enter maze by the solver.
        self.m_entranceUsed = None
        # self.m_exitUsed: Exit found and used by maze solver as the exit.
        self.m_exitUsed = None



    def solveMaze(self, maze: Maze, entrance: Coordinates):
        # TODO: Implement this for task A!
        
        #initialising the distances
        self.cell_distances = {cell: math.inf for cell in maze.getCoords()} #initialises the distance to infinity using the math module in python
        self.cell_distances[entrance] = 0 #initialising the distance at the entrance to 0

        self.cell_Queue.put((0,id(entrance),entrance)) #entrance is added to the priority queue with a distance of 0
        self.previous_cells[entrance]=None
        self.m_entranceUsed = entrance #keeping track of which entrance is used

        visited = set() #used to keep track of the visited cells

        while not self.cell_Queue.empty(): #while the priority queue is not empty
            currentDist, _,currentCell = self.cell_Queue.get() #getting the current cell and the current distance

            if currentCell in visited: #if the current cell has already been visited continue to the next iteration
                continue

            visited.add(currentCell) #adding the current cell to the set of visited cells
            self.m_cellsExplored +=1 #incrementing the explored cell counter by 1



            # since we haven't reached an exit yet we explore the neighbouring cells
            for neighbour in maze.neighbours(currentCell):#looping through each neighbour of the current cell
                edgeWeight = maze.edgeWeight(currentCell, neighbour)

                if edgeWeight == -1: #checking if there is a valid edge
                        #if the edge is not valid continue to the next iteration
                    continue
                dist = currentDist + edgeWeight #calculating the distance

                    #if we find that there is a shorter path to the neighbour
                if dist < self.cell_distances[neighbour]:
                    self.cell_distances[neighbour] = dist #update the distance
                    self.previous_cells[neighbour] = currentCell
                    self.cell_Queue.put((dist, id(neighbour), neighbour)) #putting the neighbour and the distance to it into the priority queue

            if currentCell in maze.getExits():
                self.m_exitUsed = currentCell #keeping track of the exit used

                while currentCell is not None:
                    self.m_solverPath.append(currentCell) #appends the current cell to the solver path which appends from the exit to the entrance
                    currentCell = self.previous_cells[currentCell] #updating the current cell to its previous cell
                self.m_solverPath.reverse() #using reverse so we get the path from entrance to exit
                return





                    

	

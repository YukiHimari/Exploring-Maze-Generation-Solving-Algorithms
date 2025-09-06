# -------------------------------------------------------------------
# PLEASE UPDATE THIS FILE.
# Kruskal's maze generator.
#
# __author__ = 'Yuki Himari Gunawardena'
# __copyright__ = 'Copyright 2024, RMIT University'
# -------------------------------------------------------------------


from maze.maze import Maze
from maze.util import Coordinates




class KruskalMazeGenerator():
    """
    Kruskal's algorithm maze generator.  
    TODO: Complete the implementation (Task A)
    """
	

    def generateMaze(self, maze:Maze):
        # TODO: Implement this method for task A.
        #initialising two dictionaries to store the parent cells and the ranks to compare
        parent = {}
        rank = {}

        #Union -Find functions
        def find(parent, cell):
            if parent[cell] != cell: #checks if the cell is its own parent
                #using path compression to assign each cell to point to its parent
                parent[cell] = find(parent, parent[cell]) #a recursive condition which calls the find function until the cell is its own parent
            return parent[cell] #returns the root/parent of the set that the cell belongs to

        
        def union (parent,rank, cell1, cell2):
            rootVal1 = find(parent,cell1) #finds the root of the set that cell1 is in
            rootVal2 = find(parent, cell2) #finds the root of the set that cell2 is in
            #comparing the ranks of the two cells
            if rank[rootVal1]< rank[rootVal2]: #if the rank of the first cell root is lower
                parent[rootVal1] = rootVal2 #we assign rootVal1 under rootVal2 making it the parent
            elif rank[rootVal1] > rank[rootVal2]: #if the rank of the second cell root is lower
                parent[rootVal2] = rootVal1 #we assign rootVal2 under rootVal1 making it the parent
            
            # if their ranks are the same then cell 1 is made as the root and its rank is increased by one

            else: 
                parent[rootVal2]= rootVal1
                rank[rootVal1] +=1

        #initialising the parent and rank lists
        #using the getCoords function to loop through the coordinates and assign them into the lists 
        for coord in maze.getCoords():
            parent[coord] = coord
            rank[coord] = 0 

        #retreieving all the edges in the maze
        edges = maze.getEdges()
        #print(edges[:5])  used for testing

        #used to store the edges after filtering the boundary cells
        filteredEdges = []
        for cell1, cell2,_ in edges:
            if cell1.getWeight()==0 or cell2.getWeight()==0: #if it is a boundary cell continue to the next iteration
                continue
            edge_weight = maze.edgeWeight(cell1,cell2) # get the edge weight using the edgeWeight function of the maze class
            filteredEdges.append((edge_weight, cell1, cell2))# if it is not a boundary cell then add it to the filteredEdges list along with the edge weight

        #sorting the filtered edges in ascending order of their weight
        filteredEdges.sort(key=lambda edge:edge[0])

        for edge_weight, cell1, cell2 in filteredEdges: #looping through the filtered edges
            if find(parent,cell1) !=find(parent,cell2): #if they arent in the same set
                maze.removeWall(cell1,cell2) #remove the wall between them
                union(parent, rank, cell1, cell2) #call the union function to assign them to the same set


        
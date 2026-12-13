class Graph:
    def __init__ (self, vertex):
        self.mat = [[0]*vertex  for x in range (vertex)]
        self.size = vertex


        def add_edge (self, src, dest):
            if(0 <src)
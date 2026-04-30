   #!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Mar 29 20:49:06 2020

@author: isegura
"""

#Pedro Hernández Bernaldo, 100432150, Grupo 81
#Alejandro Ranchal Samaniego, 100432239, Grupo 81

import sys

class HealthCenter():
    def __init__(self,name=None):
        self.name=name
        
    def __eq__(self,other):
        return  other!=None and self.name==other.name
    
    def __str__(self):
        return self.name


class AdjacentVertex:
  def __init__(self,vertex,weight):
    self.vertex=vertex
    self.weight=weight
  
  def __str__(self):
    return '('+str(self.vertex)+','+str(self.weight)+')'
 
class Map():
    def __init__(self):
        self.centers={}
        self.vertices={}  
    
    def addHealthCenter(self,center):
        i=len(self.centers)
        self.centers[i]=center
        self.vertices[i]=[]
        
    def _getIndice(self,center):
        for index in self.centers.keys():
            if self.centers[index]==center:
                return index
        return -1
        
    def __str__(self):
        result=''
        for i in self.vertices.keys():
            result+=str(self.centers[i])+':\n'
            for adj in self.vertices[i]:
                result+='\t'+str(self.centers[adj.vertex])+', distance:'+str(adj.weight)+'\n'
        return result
    
       
    def addConnection(self,center1,center2,distance):
        #print('new conexion:',pto1,pto2) 
        index1=self._getIndice(center1)
        index2=self._getIndice(center2)
        if index1==-1:
            print(center1,' not found!')
            return
        if index2==-1:
            print(center2,' not found!!')
            return 
        self.vertices[index1].append(AdjacentVertex(index2,distance))
        #print('adding:',index2,index1,distancia)
        self.vertices[index2].append(AdjacentVertex(index1,distance))

        
    def areConnected(self,center1,center2):
        index1=self._getIndice(center1)
        index2=self._getIndice(center2)
        if index1==-1:
            print(center1,' not found!')
            return
        if index2==-1:
            print(center2,' not found!!')
            return 
        
        for adj in self.vertices[index1]:
            if adj.vertex==index2:
                return adj.weight
        #print(pto1,pto2," no están conectados")
        return 0
            
    def removeConnection(self,center1,center2):
        index1=self._getIndice(center1)
        index2=self._getIndice(center2)
        if index1==-1:
            print(center1,' not found!')
            return
        if index2==-1:
            print(center2,' not found!!')
            return 
        
        for adj in self.vertices[index1]:
            if adj.vertex==index2:
                self.vertices[index1].remove(adj)
                break
                
        for adj in self.vertices[index2]:
            if adj.vertex==index1:
                self.vertices[index2].remove(adj)
                break
        

    def createPath(self): 
        """This function prints the vertices by dfs algorithm"""
        #print('dfs traversal:')
        # Mark all the vertices as not visited 
        visited = [False] * len(self.vertices)

        paths=[]
        for v in  self.vertices:
            if visited[v]==False:
                self._dfs(v, visited,paths)
        
        print()
        return paths
        
    def _dfs(self, v, visited,paths): 
        # Mark the current node as visited and print it 
        visited[v] = True
        #print(self.centers[v], end = ' ') 
        paths.append(self.centers[v])
        # Recur for all the vertices  adjacent to this vertex 
        for adj in self.vertices[v]: 
          i=adj.vertex
          if visited[i] == False: 
            self._dfs(i, visited,paths) 
            
            
    
    def printSolution(self,distances,previous,v): 
        """imprime los caminos mínimos desde v"""
        for i in range(len(self.vertices)):
          if distances[i]==sys.maxsize:
            print("There is not path from ",v,' to ',i)
          else: 
            minimum_path=[]
            prev=previous[i]
            while prev!=-1:
              minimum_path.insert(0,self.centers[prev])
              prev=previous[prev]
            
            minimum_path.append(self.centers[i])  
    
            print('Ruta mínima de:',self.centers[v],'->',self.centers[i],", distance", distances[i], ', ruta: ',  end= ' ')
            for x in minimum_path:
                print(x,end= ' ')
            print()
    
    def minDistance(self, distances, visited): 
        """This functions returns the vertex (index) with the mininum distance. To do this, 
        we see in the list distances. We 
        only consider the set of vertices that have not been visited"""
        # Initilaize minimum distance for next node 
        min = sys.maxsize 
    
        #returns the vertex with minimum distance from the non-visited vertices
        for i in range(len(self.vertices)): 
          if distances[i] <= min and visited[i] == False: 
            min = distances[i] 
            min_index = i 
      
        return min_index 
    
    def dijkstra(self, v=0): 
        """"This function takes the index of a delivery point pto and calculates its mininum path 
        to the rest of vertices by using the Dijkstra algoritm. Devuelve una lista con las distancias
        y una lista con los vértices anteriores a uno dado en el camino mínimo"""  
        
        
        #we use a Python list of boolean to save those nodes that have already been visited  
        visited = [False] * len(self.vertices) 
    
        #this list will save the previous vertex 
        previous=[-1]*len(self.vertices) 
    
        #This array will save the accumulate distance from v to each node
        distances = [sys.maxsize]*len(self.vertices) 
        #The distance from v to itself is 0
        distances[v] = 0
    
        for i in range(len(self.vertices)): 
          # Pick the vertex with the minimum distance vertex.
          # u is always equal to v in first iteration 
          u = self.minDistance(distances, visited) 
          # Put the minimum distance vertex in the shotest path tree
          visited[u] = True
          
          # Update distance value of the u's adjacent vertices only if the current  
          # distance is greater than new distance and the vertex in not in the shotest path tree 
          for adj in self.vertices[u]:
            i=adj.vertex
            w=adj.weight
            if visited[i]==False and distances[i]>distances[u]+w:
              distances[i]=distances[u]+w   
              previous[i]=u       
              
        #finally, we print the minimum path from v to the other vertices
        #self.printSolution(distances,previous,v)
        return previous,distances
 
    def minimumPath(self, start, end):
        """calcula la ruta mínima entre dos puntos de entrega"""
        indexStart=self._getIndice(start)
        if indexStart==-1:
            print(str(start) + " does not exist")
            return None
        indexEnd=self._getIndice(end)
        if indexEnd==-1:
            print(str(end)  + " does not exist")
            return None
        
        previous,distances=self.dijkstra(indexStart)
        
        #construimos el camino mínimo
        minimum_path=[]
        prev=previous[indexEnd]
        while prev!=-1:
            minimum_path.insert(0,self.centers[prev])
            prev=previous[prev]
            
        minimum_path.append(self.centers[indexEnd])
        return minimum_path, distances[indexEnd]
    
    
    def minimumPathBF(self,start,end):
        """"calcula y devuelve la ruta mínima entre start y end, aplicando el algoritmo de 
         Bellman-Ford. """
        minimum_path=[]
        minimumDistance=0

        #primero comprobamos que los índices de nuestros vértices son correctos, en caso de no serlo, lo imprimimos por pantalla

        indexStart=self._getIndice(start)
        if indexStart==-1:
            print(str(start) + "no existe.")
            return None

        indexEnd=self._getIndice(end)
        if indexEnd==-1:
            print(str(end)  + "no existe.")
            return None

        dv=[sys.maxsize]*len(self.vertices) #para cada vértice ponemos d[v] a infinito y p[v] a 0. p[v]=predecesor; d[v]=distancia entre los vértices
        pv=[None]*len(self.vertices) 
        dv[indexStart]=0  #excepto para el vértice incial que lo ponemos a 0

        for u in range(len(self.vertices)-1): 
            for v in range(len(self.vertices)): 
                for ad in self.vertices[v]: 
                    x=ad.vertex 
                    y=ad.weight
                    if dv[x]>dv[v]+y: 
                        dv[x]=dv[v]+y
                        pv[x]=v

        #contruimos el camino mínimo              
        prev=pv[indexEnd]
        while prev is not None:
            minimum_path.insert(0,self.centers[prev].name)
            prev=pv[prev]   
        minimum_path.append(self.centers[indexEnd].name)
        minimumDistance= dv[indexEnd]
        return  minimum_path, minimumDistance

        #El mejor de los casos se produce cuando los índices indexStart e indexEnd no están dentro del conjuto de índices de los vértices, por lo que los índices no existen y la complejidad es constante
        #El peor de los casos se da cuando el programa tenga que calcular el minimo camino entre ambos vértices, por lo que la complejidad sería cúbica

    def minimumPathFW(self,start,end):
        """"calcula y devuelve la ruta mínima entre start y end, aplicando el algoritmo de 
         Floyd-Warshall. """
        minimum_path=[]
        minimumDistance=0
        
        #primero comprobamos que los índices de nuestros vértices son correctos, en caso de no serlo, lo imprimimos por pantalla

        indexStart=self._getIndice(start)
        if indexStart==-1:
            print(str(start) + "no existe.")
            return None
        indexEnd=self._getIndice(end)
        if indexEnd==-1:
            print(str(end)  + "no existe.")
            return None


        D=[[sys.maxsize for i in range(len(self.vertices))] for j in range(len(self.vertices))] #completamos la matriz D con infinitos
        P=[[None for i in range(len(self.vertices))] for j in range(len(self.vertices))] #completamos la matriz P con None

        #Matriz D
        for j in range(len(self.vertices)):
            D[j][j]=0 #la diagonal principal es todo 0 
            for k in self.vertices[j]:
                x=k.vertex
                y=k.weight
                D[j][x]=y

        #Matriz P       
        for i in range(len(self.vertices)):
            for j in range(len(self.vertices)):
                if i==j or D[i][j]==sys.maxsize: #si la distancia es infinito o i=j (unión del vértice consigo mismo) entonces el predecesor es nulo
                    P[i][j]=None
                else: #en caso contrario, el predecesor es i
                    P[i][j]=i
                    
        for k in range(len(self.vertices)):
            for i in range(len(self.vertices)):
                for j in range(len(self.vertices)):
                    if D[i][j]>D[i][k] + D[k][j]:
                        D[i][j]=D[i][k]+ D[k][j]
                        P[i][j]=P[k][j]

        #construimos el camino mínimo
        prev=P[indexStart][indexEnd]
        while prev is not None:
            minimum_path.insert(0,self.centers[prev].name)
            prev=P[indexStart][prev] 
        minimum_path.append(self.centers[indexEnd].name)
        minimumDistance= D[indexStart][indexEnd]

        return minimum_path, minimumDistance
        ##El mejor de los casos se da cuando los índices indexStart e indexEnd no están dentro del conjuto de índices de los vértices, por lo que los índices no existen y la complejidad es constante
        #El peor de los casos se da cuando el programa tenga que calcular el minimo camino entre ambos vértices, por lo que la complejidad sería cúbica
        #La complejidad en BF y en FW es la misma

def test():
    #https://www.bogotobogo.com/python/images/Dijkstra/graph_diagram.png
   
    m=Map()
    for c in ['A','B','C','D','E','F']:
        m.addHealthCenter(HealthCenter(c))
    
    print(m)
    m.addConnection(m.centers[0],m.centers[1],7)#A,B,7
    m.addConnection(m.centers[0],m.centers[2],9)#A,C,9
    m.addConnection(m.centers[0],m.centers[5],14)#A,F,14
    
    m.addConnection(m.centers[1],m.centers[2],10)#B,C,10
    m.addConnection(m.centers[1],m.centers[3],15)#B,D,15
    
    m.addConnection(m.centers[2],m.centers[3],11)#C,D,11
    m.addConnection(m.centers[2],m.centers[5],2)#C,F,2
    
    m.addConnection(m.centers[3],m.centers[4],6)#D,E,6
    
    m.addConnection(m.centers[4],m.centers[5],9)#E,F,9
    print(m)
    
    
    c1=m.centers[0]
    c2=m.centers[3]

    print(c1,c2,' are connected?:',m.areConnected(c1,c2))
    
    c2=m.centers[1]
    print(c1,c2,' are connected?:',m.areConnected(c1,c2))
    
    m.removeConnection(c1,c2)
    print(m)
    
    print('createPath:',end=' ')
    ruta=m.createPath()
    #print('Ruta:',ruta)
    for r in ruta:
        print(r, end=' ')
    print()

    m.minimumPathBF(c1, c2)
    
    minimum_path,d=m.minimumPath(c1,c2)
    for p in minimum_path:
        print(p,end=' ')
    print('total distance:',d)
    
    
    c3=m.centers[1]
    c4=m.centers[4]
    minimumPathBF,d=m.minimumPathBF(c3,c4)
    for p in minimumPathBF:
        print(p,end=' ')
    print('total distance:',d)

    minimumPathFW,d=m.minimumPathFW(c3,c4)
    for p in minimumPathFW:
        print(p,end=' ')
    print('total distance:',d)


  
#Descomenar para usarlo en Spyder
if __name__ == '__main__':
    test()
    

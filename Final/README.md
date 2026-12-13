================================================================================
README.md - Final
================================================================================



--------------------------------------------------------------------------------
Problem 1: Introduction 
--------------------------------------------------------------------------------


--------------------------------------------------------------------------------
Problem 1: Algorithm
--------------------------------------------------------------------------------
Main Idea:

1.In order to find the longest descending ski path starting from the cell with the highest altitude. 
2.The mountain is represented as a directed graph in which each cell is a vertex and each legal downhill move is a directed edge.
3.The cells are then arranged in descending order of altitude. 
4.Dynamic Programming is used to record the maximum number of moves from a highest-altitude starting cell to each reachable cell.

step 1: read the input and identify the highest altitude
--------------------------------------------------------------------------------

1. read the number of rows 'm', the number of columns 'n', and the altitude values in the matrix
2. examine all cells to find the maximum altitude in the matrix
3. a cell containing the maximum altitude is a valid starting cell for the ski run
4. if multiple cells have the same maximum altitude, treat each of them as a possible starting cell

Expalnation: why identify the highest altitude first?

The skier starts from a highest-altitude cell and can only move to cells with strictly lower altitudes
Identifying the maximum altitude establishes the valide starting point

step2: represent the mountain as a directed graph
--------------------------------------------------------------------------------
1. Treat each cell in the altitude matrix as a vertex in a directed graph. Each vertex is identified by its altitude, row index and column index
2. For every cell, examine its eight possible neighboring positions: up, down, left, right, and the four diagonal directions
3. Create a directed edge from the current cell to a neighboring cell only if the neighboring cell is within the matrix boundaries and has a strictly lower altitude
4. Each directed edge represents one legal downhill move. A horizontal, vertical, or diagonal move each counts as one step.
5. An edge is not created when a neighboring cell has an equal or higher altitude

Expalnation: use a directed graph

The skier can only move from the higher altitude cell to the lower altitude cell. Therefore, each connection has a specific direction, from higher cell to the lower cell.

Expalnation: why is this a Directed Acyclic Graph?

Every directed edge leads to a strictly lower altitude. Therefore, it is impossible to return to a previously visited cell. 
Consequently, the graph is a Directed Acyclic Graph as it can not contain a directed cycle. 
This property make it possible to ues Dynamic Programming to find the longest path.

step3: Generate a topological order using iterative DFS
--------------------------------------------------------------------------------
1. Use Depth-First Search(DFS) to generate a topological ordering of all vertices in the directed graph

2. Maintain a state for every cell:
   2.1 ' NOT_STARTED': the cell has not been visited
   2.2 ' IN_PROGRESS': the cell has been visited and its neighbors are still being explored
   2.3 ' DONE': all valid lower-altitude neighbors of the cell have been explored

3. Use an stack instead of recursive function calls. Each stack entry stores the current cell and the index of the next neighboring direction to examine.

4. Scan all cells in the matrix in row-major order (from left to right and from top to bottom). If a cell is NOT_STARTED, start a new DFS traversal from that cell.

5. When a DFS traversal begins, mark the starting cell as 'IN_PROGRESS' and push it onto the stack.

6. While the stack is not empty, examine the next of the current cell's eight neighboring positions:

   6.1 If the neighboring position is outside the matrix boundaries or its altitude is equal to or higher than the current cell's altitude, skip it because it is not a legal downhill move.

   6.2 If the neighbor is NOT_STARTED, mark it as IN_PROGRESS and push it onto the stack to explore it before continuing with the current cell.

   6.3 If the neighbor is already DONE, skip it because all of its outgoing edges have already been explored.

7. If all eight neighboring positions have been examined, pop the current cell from the stack, mark it as DONE, and append it to a DONE list.

8. Continue until every cell in the matrix has been visited and marked DONE.

9. Reverse the DONE list to obtain the topological order of the graph.

Explaination: Why use DFS to generate a topological order?

The graph is a DAG, so a topological ordering exists. In DFS, a cell is marked DONE only after all of its valid lower-altitude neighbors have been fully explored. Therefore, a cell is added to the DONE list after all vertices reachable through its outgoing edges have been completed.

Reversing the DONE list places each higher-altitude vertex before its lower-altitude neighbors. This produces a valid topological order for the graph.

Explaination: Why use an explicit stack instead of recursion?

DFS naturally uses a stack to keep track of the current path. The lecture demonstrates this using the IN PROGRESS vertices. An explicit stack performs the same depth-first exploration without relying on Python's recursive call stack.

Each stack entry also stores the next neighboring direction to examine. This allows the algorithm to return to a previous cell and continue checking its remaining neighbors after a deeper branch has been completed.

step4: Initialize the Dynamic Programming table 
--------------------------------------------------------------------------------

1. create a two-dimentional DP table with the same dimensions as the altitude matrix

2. define DP[i][j] as the maximum number of moves from any highest-altitude starting cell to cell(i,j), following only valid descending moves

3. Initialize every entry in the DP table to -1. This indicates that no valid descending path from a highest-altitude starting cell has reached that cell yet.

4. set the DP value of every cell whose altitude equals the maximum altitude to 0

* Explaination: Why initialize the starting cells to 0?

A path starts at a highest-altitude cell. Before making any move, the skier has traveled zero steps. Therefore, the initial DP value of each valid starting cell is 0.

If multiple cells have the same maximum altitude, initialize all of them to 0, allowing the algorithm to consider every valid highest-altitude starting location.

* Explaination: Why initialize the other cells to -1?

A value of -1 indicates that a cell has not yet been reached by any valid descending path from a highest-altitude starting cell. This allows the algorithm to distinguish reachable cells from cells that cannot be part of a valid ski path starting at the highest altitude.

step 5: Process the cells in topological order and update the DP table
--------------------------------------------------------------------------------

1. Starting from the highest vertex, traverse the topological order obtained in Step 3.

2. For each cell(i,j), frist check its DP value

3. If DP[i][j] is -1, skip the cell as it can not be reached from any highest-altitude starting cell through a valid descending path

4. Otherwise, examine all 8 neighboring positions

5. for each neighbor(x,y), check the following two conditions:
   5.1 the neighbor must be within the matrix boundaries
   5.2 the neighbor's altitude must be strictly lower than the current cell's altitude

6. if both conditions are satisfied, a legal downhill move exists from (i,j) to (x,y). Update the neighbor's DP value using:
   DP[X][Y] = max(DP[x][y], DP[i][j]+1)
   6.1 'DP[i][j]+1' represents a path that reaches the neighboring cell by taking one additional move from the current cell.
   6.2 Use max() because the same cell may be reached through different descending paths. The DP table must retain the greatest number of moves        found so far.

7. continue until every cell in the topological order has been processed

* Explaination: Why process the cells in topological order?

Every directed edge goes from a higher-altitude cell to a lower-altitude cell. The topological order therefore places each higher-altitude predecessor before its lower-altitude neighbor.

When a cell is processed, all of its possible higher-altitude predecessors have already been processed. Their DP values are therefore available.

By examining every legal downhill move and keeping the maximum value, the algorithm considers all possible paths from the highest-altitude starting cells and records the longest path found for each reachable cell.

step 6: Dtermine and output the final answer
--------------------------------------------------------------------------------
1. After all cells in the topological order have been processed, examine the DP table and find the maximum value in the entire DP table.

2. This maximum value represents the greatest number of moves in any valid descending ski path starting from a highest-altitude cell.

3. Print this value as a single line.

--------------------------------------------------------------------------------
Problem 1: interesting aspects
--------------------------------------------------------------------------------


--------------------------------------------------------------------------------
Problem 1: How to run
--------------------------------------------------------------------------------




--------------------------------------------------------------------------------
Problem 3: Paving the Park Trails Using Kruskal's Algorithm
--------------------------------------------------------------------------------


--------------------------------------------------------------------------------
Problem 3: Introduction 
--------------------------------------------------------------------------------


--------------------------------------------------------------------------------
Problem 3: Algorithm
--------------------------------------------------------------------------------
The algorithm uses Kruskal's Algorithm and a self-implemented Union-Find (Disjoint Set Union) structure to find a Minimum Spanning Tree (MST) with the lowest possible total cost.

The algorithm sorts all trails by cost and considers them from the lowest cost to the highest cost. Union-Find is used to determine whether adding a trail would create a cycle. A trail is accepted only when its two endpoints belong to different groups. The algorithm stops as soon as ‘n - 1’ trails have been accepted, because all sites are then connected with no cycles.

step 1: read the input and store the sites and trails
--------------------------------------------------------------------------------

1. Read the first line and store all site names. Each site represents a vertex in the graph.

2. Assign a unique index to each site so that it can be used in the Union-Find structure.

3. Read each remaining line as one trail containing two site names and a whole-number cost.

4. Store each trail as a record containing its first endpoint, second endpoint, cost, and original input position.

5. Preserve the original endpoint order and input information for every trail, because the output must print each accepted trail exactly as it appears
   in the input.

6. Treat every input trail line as a separate edge. Do not remove repeated pairs of sites, even if the same pair appears more than once with different costs or with the names in reversed order.

7. Let 'n' be the number of sites and 'm' be the number of possible trails.

** Explaination: Why represent the park as a weighted undirected graph? **

The sites are the vertices, and the trails are the edges connecting them. Since visitors can walk along a trail in either direction, the graph is undirected. Each edge has a weight representing the cost of paving that trail. This graph representation allows the problem to be solved as a Minimum Spanning Tree problem.

** Explaination: Why preserve the original trail information? **

The problem requires accepted trails to be printed in the order Kruskal's Algorithm accepts them, with each trail written exactly as it appears in the input. Therefore, the algorithm must retain the original endpoint order and cost of every trail instead of reconstructing the output from the sorted graph.


Step 2: Sort all trails by cost
--------------------------------------------------------------------------------

1. Sort all trail records in ascending order of cost, from the lowest cost to the highest cost

2. Do not combine or remove trails that connect the same pair of sites. Each trail must be considered according to its cost and its original input position

** Explaination: Why sort the trails by cost? **

It considers the cheapest available trail first and accepts it if adding it connects two different groups without creating a cycle.
Sorting the trails in ascending order ensures that the algorithm always considers lower-cost trails before higher-cost trails.

** Explaination: Why preserve input order when costs are equal?
The problem explicitly requires trails with equal costs to be considered in their original input order.

Step 3: Initialize the union-find structure
--------------------------------------------------------------------------------

1. create a parent array and a size array for all n sites
2. use' MAKE-SET(x)'to initialize each site as an  independent group:
   2.1 set' parent[x] = x', meaning that each site is initially its own parent and leader
   2.2 set'size[x] = 1', because each group initially contains one site
3. at this point, all sites belong to separate groups
4. initialize an empty list to store the accepted trails and set the total cost to 0


** Explaination: how dose union-find work? **
--------------------------------------------------------------------------------
Union-Find is a data structure that maintains disjoint groups of connected sites. Each group has a representative, also called its root or leader. Every site stores a parent pointer that eventually leads to the representative of its group

It supports three main operations:

'MAKE-SET(x)': Create a new group containing only site x. Initially, x is its own leader

'FIND(x)': Follow the parent links until reaching the root of the group. The root identifies which group contains site x

'UNION(a, b)': Find the roots of the two sites. If the roots are different, merge their groups by connecting one root to the other

** Explaination: why use union-find ? **
--------------------------------------------------------------------------------
As trails are accepted, separate groups of sites gradually merge into larger connected groups. Union-Find makes it possible to determine efficiently whether two sites are already connected, even when they are connected indirectly through several previously accepted trails.


step 4: Scan the sorted trails and use Union-FIND to detect cycles
--------------------------------------------------------------------------------

1. Examine the sorted trails one at a time, starting with the lowest-cost trail

2. For each trail (u, v, cost), use 'FIND(u)' and 'FIND(v)' to obtain the representatives of its two endpoint groups

3. Compare the two representatives


Case 1: The representatives are different

1. The two endpoints belong to different groups
2. Accept the trail because it connects two previously separate groups without creating a cycle
3. Add the original trail record to the accepted-trail list
4. Add its cost to the total cost
5. Call UNION(u, v) to merge the two groups


Case 2: The representatives are the same.

1. The two endpoints already belong to the same group
2. This means there is already a path connecting them through previously accepted trails
3. Reject the current trail because accepting it would create a cycle
4. Do not change the accepted-trail list or the total cost

** Explaination: Why does comparing the representatives detect a cycle? **

1. If two endpoints have the same representative, they are already connected through the accepted trails. Adding another edge between them would create a cycle.

2. If their representatives are different, they are in separate groups. Connecting them joins two components and does not create a cycle.

3. The Union-Find parent links are only used to maintain group membership. 


** Explaination: Why use Union by Size and Path Compression? **

To make the Union-Find operations more efficient:

Union by Size: When merging two groups, attach the root of the smaller group to the root of the larger group. Update the size of the new group.

Path Compression: During FIND(x), make the visited nodes point directly to the root. This shortens future searches through the parent structure.


step5: stop when all sites are connected

1. After each accepted trail, check the number of accepted trails

2. Stop immediately when the number of accepted trails reaches n - 1

3. At this point, all n sites are connected, and the accepted trails form a spanning tree with no cycles

4. Do not examine any remaining trails after this condition is reached


** Explaination: Why stop after accepting n - 1 trails? **

A spanning tree with n vertices always contains exactly n - 1 edges. Since every accepted trail connects two different groups, accepting a trail never creates a cycle. Each accepted trail reduces the number of separate groups by one. Initially there are n groups. After accepting n - 1 trails, only one group remains, meaning all sites are connected.

step6: handle special cases and output the result

1. If there is only one site, no trail is necessary. Print 'Trails' to pave: followed by 'Total cost: 0'.

2. If all possible trails have been examined and fewer than n - 1 trails have been accepted, the graph cannot connect all sites. Print 'Cannot connect all sites'.

3. Otherwise, print 'Trails to pave': followed by all accepted trails in the order they were accepted. Each trail must retain its original endpoint order and cost from the input.

Finally, print 'Total cost': followed by the sum of the costs of all accepted trails.




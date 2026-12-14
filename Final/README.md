================================================================================
README.md - Final
================================================================================

--------------------------------------------------------------------------------
Problem 1: Introduction 
--------------------------------------------------------------------------------
Main Idea:

1.In order to find the longest descending ski path starting from the cell with the highest altitude. 
2.The mountain is represented as a directed graph in which each cell is a vertex and each legal downhill move is a directed edge.
3.The cells are then arranged in descending order of altitude. 
4.Dynamic Programming is used to record the maximum number of moves from a highest-altitude starting cell to each reachable cell.

--------------------------------------------------------------------------------
Problem 1: Algorithm
--------------------------------------------------------------------------------

step 1: read the input and identify the highest altitude
--------------------------------------------------------------------------------

1. read the number of rows 'm', the number of columns 'n', and the altitude values in the matrix
2. examine all cells to find the maximum altitude in the matrix
3. a cell containing the maximum altitude is a valid starting cell for the ski run
4. if multiple cells have the same maximum altitude, treat each of them as a possible starting cell

**Expalnation: why identify the highest altitude first?**

The skier starts from a highest-altitude cell and can only move to cells with strictly lower altitudes
Identifying the maximum altitude establishes the valide starting point

step2: represent the mountain as a directed graph
--------------------------------------------------------------------------------
1. Treat each cell in the altitude matrix as a vertex in a directed graph. Each vertex is identified by its altitude, row index and column index
2. For every cell, examine its eight possible neighboring positions: up, down, left, right, and the four diagonal directions
3. Create a directed edge from the current cell to a neighboring cell only if the neighboring cell is within the matrix boundaries and has a strictly lower altitude
4. Each directed edge represents one legal downhill move. A horizontal, vertical, or diagonal move each counts as one step.
5. An edge is not created when a neighboring cell has an equal or higher altitude

**Expalnation: use a directed graph**

The skier can only move from the higher altitude cell to the lower altitude cell. Therefore, each connection has a specific direction, from higher cell to the lower cell.

**Expalnation: why is this a Directed Acyclic Graph?**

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

**Explaination: Why use DFS to generate a topological order?**

The graph is a DAG, so a topological ordering exists. In DFS, a cell is marked DONE only after all of its valid lower-altitude neighbors have been fully explored. Therefore, a cell is added to the DONE list after all vertices reachable through its outgoing edges have been completed.

Reversing the DONE list places each higher-altitude vertex before its lower-altitude neighbors. This produces a valid topological order for the graph.

**Explaination: Why use an explicit stack instead of recursion?**

DFS naturally uses a stack to keep track of the current path. The lecture demonstrates this using the IN PROGRESS vertices. An explicit stack performs the same depth-first exploration without relying on Python's recursive call stack.

Each stack entry also stores the next neighboring direction to examine. This allows the algorithm to return to a previous cell and continue checking its remaining neighbors after a deeper branch has been completed.

step4: Initialize the Dynamic Programming table 
--------------------------------------------------------------------------------

1. create a two-dimentional DP table with the same dimensions as the altitude matrix

2. define DP[i][j] as the maximum number of moves from any highest-altitude starting cell to cell(i,j), following only valid descending moves

3. Initialize every entry in the DP table to -1. This indicates that no valid descending path from a highest-altitude starting cell has reached that cell yet.

4. set the DP value of every cell whose altitude equals the maximum altitude to 0

**Explaination: Why initialize the starting cells to 0?**

A path starts at a highest-altitude cell. Before making any move, the skier has traveled zero steps. Therefore, the initial DP value of each valid starting cell is 0.

If multiple cells have the same maximum altitude, initialize all of them to 0, allowing the algorithm to consider every valid highest-altitude starting location.

**Explaination: Why initialize the other cells to -1?**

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
   6.2 Use max() because the same cell may be reached through different descending paths. The DP table must retain the greatest number of           moves found so far.

7. continue until every cell in the topological order has been processed

**Explaination: Why process the cells in topological order?**

Every directed edge goes from a higher-altitude cell to a lower-altitude cell. The topological order therefore places each higher-altitude predecessor before its lower-altitude neighbor.

When a cell is processed, all of its possible higher-altitude predecessors have already been processed. Their DP values are therefore available.

By examining every legal downhill move and keeping the maximum value, the algorithm considers all possible paths from the highest-altitude starting cells and records the longest path found for each reachable cell.

step 6: Dtermine and output the final answer
--------------------------------------------------------------------------------
1. After all cells in the topological order have been processed, examine the DP table and find the maximum value in the entire DP table.

2. This maximum value represents the greatest number of moves in any valid descending ski path starting from a highest-altitude cell.

3. Print this value as a single line.

--------------------------------------------------------------------------------
Problem 1: Interesting Aspects
--------------------------------------------------------------------------------
1. Uses an iterative DFS-based topological ordering to process cells in a valid order without recursion.

2. Combines topological sorting with dynamic programming to find the longest descending path starting from any cell, considering all eight neighboring directions.

--------------------------------------------------------------------------------
Problem 1: How to run
--------------------------------------------------------------------------------

Run the program from the 'Final' directory using Python 3. The input files are located in the 'Input/skiInput/' directory.

The following commands run the program on all eight supplied test files:

**Test 1**

python3 ski.py < Input/skiInput/ski_input1.txt
Expected output: `9`

**Test 2**

python3 ski.py < Input/skiInput/ski_input2.txt

Expected output: `10`

**Test 3**

python3 ski.py < Input/skiInput/ski_input3.txt

Expected output: `273`

**Test 4**

python3 ski.py < Input/skiInput/ski_input4.txt

Expected output: `0`

**Test 5**

python3 ski.py < Input/skiInput/ski_input5.txt

Expected output: `0`

**Test 6**

python3 ski.py < Input/skiInput/ski_input6.txt

Expected output: '35'

**Test 7**

python3 ski.py < Input/skiInput/ski_input7.txt

Expected output: '5'

**Test 8**

python3 ski.py < Input/skiInput/ski_input8.txt

Expected output: '761'

All eight supplied test files were executed successfully, and the program produced the expected results.

--------------------------------------------------------------------------------
Problem 2: Introduction 
--------------------------------------------------------------------------------

Main Idea:

The algorithm uses a self-implemented Priority Queue based on a Max Heap to determine whether all cracks can be repaired before the floodwater reaches the threshold. The main idea is to repair the currently largest unfixed crack at each time unit. Instead of repeatedly calculating the growing size of every crack, the algorithm assigns each crack a fixed priority based on its initial size and arrival time. A Max Heap stores the unfixed cracks so that the crack with the highest priority can be selected efficiently.

The algorithm also maintains the number of remaining cracks and the sum of their priorities. These values allow the total water flow from all unfixed cracks to be calculated in constant time. When no cracks are waiting to be repaired, the simulation skips directly to the next arrival time and accounts for the water drained during the empty time units.

--------------------------------------------------------------------------------
Problem 2: Algorithm
--------------------------------------------------------------------------------

step1: read the input and initialize the simulation
--------------------------------------------------------------------------------

1. read the number of cracks 'n', the fllod threshold 'threshold', and the drainage amount 'drain'.
2. read the 'n'crack records. each record contains:
   2.1 'arrival_time': the time unit in which the crack appears
   2.2 'initial_size': the initial size of the crack
3. the input records are already listed in non-decreasing order of arrival time, so they can be processed in their original order without sorting them
4. initialize the current time to 0
5. initialize the current floodwater level and the maximum water level to 0
6. initialize an empty Max Heap to store the cracks that have appeared but have not yet been repaired

**Explaination: Why use the given arrival order?**

The problem guarantees that cracks are listed in non-decreasing order of arrival time. Therefore, the algorithm can read and process the cracks from beginning to end, adding each group of new cracks when its arrival time is reached. No additional sorting of the input records is necessary.

step2: calculate a fixed priority for each crack
--------------------------------------------------------------------------------

1. let 'a[i]' be the arrival time of crack i, and let 's[i]' be its initial size
2. a crack increases in size by 1 at the end of every time unit in which it remains unfixed
3. at the beginning of time unit 't', the current size of an unfixed crack is: ' current_size[i] = s[i] + (t - a[i])'
4. rearrange the expression: ' current_size[i] = t + (s[i] - a[i])'
5. define the fixed priority of crack 'i' as: 'priority[i] = s[i] - a[i]'
6. since all available cracks are compared at the same current time 't', the crack with the largest priority also has the largest current size
7. store each crack in the Max Heap using its priority as the key. Retain its arrival time, initial size or input position as needed to identify the crack

**Explaination: Why use a fixed priority instead of recalculating every crack's size?**

At any given time 't', every unfixed crack's current size includes the same additional value 't'. Therefore, comparing current sizes is equivalent to comparing their fixed priorities 's[i] - a[i]'.

The relative order of the crack sizes does not change while the cracks remain unfixed. Consequently, the algorithm does not need to increase every crack's stored priority at the end of each time unit.

step3: Implement a Priority Queue using a Max Heap
--------------------------------------------------------------------------------
1. Implement a Priority Queue using a Max Heap stored in an array-based complete binary tree.

2.Each heap entry contains two values:

2.1 'priority': the crack's fixed priority, used as the key.

2.2 'input_index': the crack's original input position, used to identify the crack and to break ties consistently.

3. Maintain the Max Heap property: the priority of each parent must be greater than or equal to the priorities of its children. Therefore, the root always contains a crack with the maximum priority.

4. Use the following index relationships for a heap stored in a zero-based array:

   4.1 Parent index: (i - 1) // 2

   4.2 Left child index: 2 * i + 1

   4.3 Right child index: 2 * i + 2

**Insertion and Upheap Bubbling**

When a new crack appears:

1. Create a heap entry containing its priority and original input position.

2. Insert the new entry at the end of the heap array. This preserves the complete binary tree property because the last level is filled from left to right.

3. Compare the new entry with its parent.

4. If the new entry has a higher priority than its parent, swap the two entries.

5. Continue comparing the entry with its new parent and swapping whenever the Max Heap property is violated.

6. Stop when the entry reaches the root or its parent has an equal or higher priority.

**Explaination: Why use Upheap Bubbling?**

Inserting a new entry at the end of the heap preserves the complete binary tree property, but the new entry may violate the Max Heap property. Upheap Bubbling restores the heap order by repeatedly comparing the new entry with its parent and moving it toward the root when necessary.

Extract-Max and Downheap Bubbling

When a crack needs to be repaired, remove the root entry using Extract-Max:

Save the root entry, which contains the maximum-priority crack.

Replace the root with the last entry in the heap.

Remove the last position from the heap array.

Compare the replacement entry with its left and right children.

Select the child with the higher priority. If the replacement entry has a lower priority than that child, swap them.

Continue comparing the replacement entry with its children at its new position, swapping with the higher-priority child whenever the Max Heap property is violated.

Stop when the replacement entry has a higher or equal priority than both children, or when it reaches a leaf position.

This process is called Downheap Bubbling.

The saved root entry is returned as the crack selected for repair.

If multiple cracks have the same priority, use their original input positions to establish a consistent order. Since their current sizes are equal at the same time, repairing either one has the same effect on the total water flow.

**Explaination: Why use a Max Heap?**

A Max Heap is suitable because the algorithm must repeatedly select the unfixed crack with the highest priority. The root of a Max Heap always contains the maximum key, allowing the algorithm to identify and remove the next crack to repair without searching through all unfixed cracks.

**Explaination: Why use an array-based complete binary tree?**

A heap is a complete binary tree. Every level is full except possibly the last level, which is filled from left to right. This structure can be represented efficiently using an array without gaps.

step4: repair one crack in each time unit
--------------------------------------------------------------------------------

at the beginning of each time unit 't', follow the order specified by the problem:
1. insert all new cracks that appear at time 't' into the Max Heap
2. if the heap is not empty, extract the crack eith the maximum priority. This represents repairing that crack during the current time unit
3. remove its priority from 'priority_sum'
4. decrease 'remaining_count' by 1
5. the extracted crack is no longer included in the total water flow for this time unit

**Explaination: which crack should be repaired first, and why?**

The algorithm repairs the currently largest unfixed crack. To justify this choice, consider two available cracks, A and B, where A is currently larger than B. Suppose a repair schedule repairs B first and repairs A at a later time

The two repair times can be exchanged: repair A first and B later instead. Both cracks were already available at the first repair time, so the exchanged schedule is valid. Because both cracks increase in size by the same amount during each time unit, B remains no longer than A while both are unfixed. Therefore, keeping B instead of A during the time between the two repair operations produces no greater water flow.

After second repair time, both cracks have been repaired in either schedule, so the other cracks are unaffected. Thus, exchanging the two repair operations can not increase the water level at ant time. Repeating this exchange supports the rul of repairing the largest available crack first.

Since the water level is updated using the previous water level, the total incoming flow, and the fixed drainage amount, a schedule with no greater incoming flow at every time unit can not produce a higher water level.

step5: calculate the total flow without updating evey crack's size
--------------------------------------------------------------------------------

After repairing one crack, calculate the total size of all remaining unfixed cracks. 

For an unfixed crack 'i' at time 't': 'current_size[i] = t + priority[i]'

If 'remaining_count' is the number of unfixed cracks and ' priority_sum' is the sum of their prioritues, the total incoming water from all remaining cracks is : 'total_flow = remaining_count * t + priority_sum'

1. Use this formula to calculate the total flow in constant time.
2. Do not loop through all unfixed cracks to update their sizes.
3. At the end of the time unit, the remaining cracks increase in size by 1. This increase is automatically reflected when the next time unit is used in the formula.

**Explaination: why dose this optimization work?**

Every remaining crack grows at exactly the same rate. Instead of updating every crack individually, the algorithm represents the total flow using the number of remaining cracks and the sum of their fixed priorities. When time increases from 't' to 't + 1', the expression 'remaining_count * t + priority_sum' automatically increases by 'remaining_count', which accounts for the growth of every remaining crack. This avoids repeatedly modifying all entries in the heap.

step6: update the floodwater level and check the threshold
--------------------------------------------------------------------------------
1. calculate the new water level after adding the total flow from the remaining cracks and subtracting the drainiage amount
2. the water level can not be negative, so use: 'water = max(0, water + total_flow - drain)'
3. update the historical maxinmum water level: ' max_water = max(max_water, water)'
4. if the new water level is greater than or equal to the threshold, flooding occurs immediately
5. in that case, stop the simulation and output:
   5.1 'FLOOD'
   5.2 the current time unit
   5.3 the current water level

**Explaination: why check the threshold after every time unit?**

The problem states that flooding occurs as soon as the water level equals or exceeds the threshold during the water adjustment step. Therefore, the algorithm must check the threshold immediately after calculating the new water level and before moving to the next time unit.

step7: skip time units when no unfixed cracks are present
--------------------------------------------------------------------------------

1. if the Max Heap becomes empty but some cracks have not yet appeared, find the  arrival time of the next crack
2. during the time units before that arrival, there are no unfixed cracks and no incoming water from cracks
3. water continues to drain during these empty time units
4. instead of simulating each empty time unit separately, calculate the time gap: 'gap = next_arrival_time - current_time'
5. update the water level directly: 'water = max(0, water - drain * gap)'
6. set the current time to the next crack's arrival time and continue the simulation

**Explaination: why skip empty time units?**

When no unfixed cracks are present, the only change in the water level is drainage. The water level can only decrease or remain at zero, so it cannot cause a new flood during this interval.

Calculating the total drainage for the entire gap produces the same result as simulating each empty time unit individually, but avoids unnecessary iterations when arrival times are far apart.

step 8: Determine the final result
--------------------------------------------------------------------------------

1. continue the sumulation until all cracks have appeared and the Max Heap becomes empty
2. if the threshold was reached during any time unit, the algorithm has already stopped and reported the flooding time and water level
3. if all cracks have been repaired and the water level never reached the theshold, output: 'SAFE'; The maximum water level recorded during the simulation
4. The water continues to drain after all cracks are repaired, but it can not increases the historical maximum. Therefore, no additional time simulation is needed after the final crack has been fixed.

 Time Optimization
--------------------------------------------------------------------------------

Let 'n' be the total number of cracks

The algorithm uses the following optimizations to handle large input files efficently:

1. Custom Priority Queue / Max Heap: The Priority Queue is implemented using an array-based Max Heap rather than a built-in heap library. Each crack is inserted once and extracted at most once. Insertion uses Upheap Bubbling, and extraction uses Downheap Bubbling. Each operation requires 'o(log n)' time.
2. Fixed Priorities: the priority ' initial_size - arrival_time' never changes. The algorithm dose not update every crack's size after each time unit
3. Aggregate Flow Calculation: the total incoming flow is calculated using 'remaining_count * current_time + priority_sum', which requires 'o(1)' time instead of scanning all unfixed cracks
4. Event-Driven Simulation: when the heap is empty, the algorithm jumps directly to the next arrival time and calculates the total drainage for the skipped interval in one operation
5. Already Sorted Arrivals: Since the input is given in non-deceasing arrival-time order, no additional sorting of crack records is necessary

Each crack is inserted and extracted at most once. The number of time units processed while the heap is non-empty is therefore at most 'n', because one crack is repaired in each such time unit. Empty intervals are skipped in constant time.

Therefore, the overall time complexity is: 'o(n log n)'. The Max Heap and the input records require 'o(n)' auxiliary space.



--------------------------------------------------------------------------------
Problem2: Interesting Aspects
--------------------------------------------------------------------------------
Implements a custom Max Heap to efficiently select the crack with the highest current size.

Uses event-driven simulation and an aggregate flow calculation to handle large inputs efficiently, avoiding unnecessary time-by-time processing when no cracks are active.

--------------------------------------------------------------------------------
Problem2: How to Run
--------------------------------------------------------------------------------

Run the program from the ‘Final’ directory using Python 3. The input files are located in the ‘Input/floodInput/’ directory.

To run the program with an individual test file, use the following commands:

python3 flood.py < Input/floodInput/flood_1.txt
python3 flood.py < Input/floodInput/flood_2.txt
python3 flood.py < Input/floodInput/flood_3.txt
python3 flood.py < Input/floodInput/flood_4.txt
python3 flood.py < Input/floodInput/flood_5.txt
python3 flood.py < Input/floodInput/flood_6.txt
python3 flood.py < Input/floodInput/flood_7.txt
python3 flood.py < Input/floodInput/flood_8.txt
python3 flood.py < Input/floodInput/flood_9.txt
python3 flood.py < Input/floodInput/flood_10.txt
python3 flood.py < Input/floodInput/flood_11.txt
python3 flood.py < Input/floodInput/flood_12.txt

All twelve supplied test files were executed successfully, and their outputs matched the expected results.

 
--------------------------------------------------------------------------------
Problem 3: Paving the Park Trails Using Kruskal's Algorithm
--------------------------------------------------------------------------------


--------------------------------------------------------------------------------
Problem 3: Introduction 
--------------------------------------------------------------------------------
Main Idea:

The algorithm uses Kruskal's Algorithm and a self-implemented Union-Find (Disjoint Set Union) structure to find a Minimum Spanning Tree (MST) with the lowest possible total cost.

The algorithm sorts all trails by cost and considers them from the lowest cost to the highest cost. Union-Find is used to determine whether adding a trail would create a cycle. A trail is accepted only when its two endpoints belong to different groups. The algorithm stops as soon as ‘n - 1’ trails have been accepted, because all sites are then connected with no cycles.

--------------------------------------------------------------------------------
Problem 3: Algorithm
--------------------------------------------------------------------------------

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

**Explaination: Why represent the park as a weighted undirected graph?**

The sites are the vertices, and the trails are the edges connecting them. Since visitors can walk along a trail in either direction, the graph is undirected. Each edge has a weight representing the cost of paving that trail. This graph representation allows the problem to be solved as a Minimum Spanning Tree problem.

**Explaination: Why preserve the original trail information?**

The problem requires accepted trails to be printed in the order Kruskal's Algorithm accepts them, with each trail written exactly as it appears in the input. Therefore, the algorithm must retain the original endpoint order and cost of every trail instead of reconstructing the output from the sorted graph.


Step 2: Sort all trails by cost
--------------------------------------------------------------------------------

1. Sort all trail records in ascending order of cost, from the lowest cost to the highest cost

2. Do not combine or remove trails that connect the same pair of sites. Each trail must be considered according to its cost and its original input position

**Explaination: Why sort the trails by cost?**

It considers the cheapest available trail first and accepts it if adding it connects two different groups without creating a cycle.
Sorting the trails in ascending order ensures that the algorithm always considers lower-cost trails before higher-cost trails.

**Explaination: Why preserve input order when costs are equal?**

The problem explicitly requires trails with equal costs to be considered in their original input order.

Step 3: Initialize the union-find structure
--------------------------------------------------------------------------------

1. create a parent array and a size array for all n sites
2. use' MAKE-SET(x)'to initialize each site as an  independent group:
   2.1 set' parent[x] = x', meaning that each site is initially its own parent and leader
   2.2 set'size[x] = 1', because each group initially contains one site
3. at this point, all sites belong to separate groups
4. initialize an empty list to store the accepted trails and set the total cost to 0


**Explaination: how dose union-find work?**

Union-Find is a data structure that maintains disjoint groups of connected sites. Each group has a representative, also called its root or leader. Every site stores a parent pointer that eventually leads to the representative of its group

It supports three main operations:

'MAKE-SET(x)': Create a new group containing only site x. Initially, x is its own leader

'FIND(x)': Follow the parent links until reaching the root of the group. The root identifies which group contains site x

'UNION(a, b)': Find the roots of the two sites. If the roots are different, merge their groups by connecting one root to the other

**Explaination: why use union-find ?**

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

**Explaination: Why does comparing the representatives detect a cycle?**

1. If two endpoints have the same representative, they are already connected through the accepted trails. Adding another edge between them would create a cycle.

2. If their representatives are different, they are in separate groups. Connecting them joins two components and does not create a cycle.

3. The Union-Find parent links are only used to maintain group membership. 


**Explaination: Why use Union by Size and Path Compression?**

To make the Union-Find operations more efficient:

Union by Size: When merging two groups, attach the root of the smaller group to the root of the larger group. Update the size of the new group.

Path Compression: During FIND(x), make the visited nodes point directly to the root. This shortens future searches through the parent structure.


step5: stop when all sites are connected
--------------------------------------------------------------------------------

1. After each accepted trail, check the number of accepted trails

2. Stop immediately when the number of accepted trails reaches n - 1

3. At this point, all n sites are connected, and the accepted trails form a spanning tree with no cycles

4. Do not examine any remaining trails after this condition is reached


**Explaination: Why stop after accepting n - 1 trails?**

A spanning tree with n vertices always contains exactly n - 1 edges. Since every accepted trail connects two different groups, accepting a trail never creates a cycle. Each accepted trail reduces the number of separate groups by one. Initially there are n groups. After accepting n - 1 trails, only one group remains, meaning all sites are connected.

step6: handle special cases and output the result
--------------------------------------------------------------------------------

1. If there is only one site, no trail is necessary. Print 'Trails' to pave: followed by 'Total cost: 0'.

2. If all possible trails have been examined and fewer than n - 1 trails have been accepted, the graph cannot connect all sites. Print 'Cannot connect all sites'.

3. Otherwise, print 'Trails to pave': followed by all accepted trails in the order they were accepted. Each trail must retain its original endpoint order and cost from the input.

Finally, print 'Total cost': followed by the sum of the costs of all accepted trails.


--------------------------------------------------------------------------------
Problem3: Interesting Aspects
--------------------------------------------------------------------------------

Implements Kruskal's algorithm with a Union-Find data structure to construct a minimum spanning tree.

Uses path compression and union by size to make connectivity checks and set merging efficient, while also detecting whether all sites can be connected.

--------------------------------------------------------------------------------
Problem3: How to Run
--------------------------------------------------------------------------------
Run the program from the 'Final' directory using Python 3. The input files are located in the 'Input/parkInput/' directory.

The following commands run the program on all eight supplied test files:

**Test 1**

python3 kruskal.py < Input/parkInput/park_input1.txt

Expected total cost: `23`

**Test 2**

python3 kruskal.py < Input/parkInput/park_input2.txt

Expected output:
```text
Trails to pave:
Total cost: 0
```

**Test 3**

python3 kruskal.py < Input/parkInput/park_input3.txt

Expected total cost: `15`

**Test 4**

python3 kruskal.py < Input/parkInput/park_input4.txt

Expected output:
```text
Cannot connect all sites
```

**Test 5**

python3 kruskal.py < Input/parkInput/park_input5.txt

Expected total cost: `22`

**Test 6**

python3 kruskal.py < Input/parkInput/park_input6.txt

Expected total cost: `56`

**Test 7**

python3 kruskal.py < Input/parkInput/park_input7.txt

Expected total cost: `52`

**Test 8**

python3 kruskal.py < Input/parkInput/park_input8.txt

Expected total cost: `230`

All eight supplied test files were executed successfully, and the program produced the expected results.

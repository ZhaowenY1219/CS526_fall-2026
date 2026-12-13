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

step3: 

================================================================================
README.md - Homework_7
================================================================================

--------------------------------------------------------------------------------
Problem_1
--------------------------------------------------------------------------------

--------------------------------------------------------------------------------
Problem_1: Introduction
--------------------------------------------------------------------------------


--------------------------------------------------------------------------------
Problem_1: Algorithm
--------------------------------------------------------------------------------

Part 1: Merge Sort
--------------------------------------------------------------------------------
step 1: check the base case
1. check the length of the input list
2. if the list contains zero or one element, return it directly as it is already sorted
3. otherwise, continue to divide the list into smaller parts

step2: divide the list into two halves

1. calculate the middle position of the list: "mid = len(values) // 2 "
2. divide the list into two consecutive parts:
   2.1 left half: " values[:mid] "
   2.2 right half: " values[mid:] "
3. these two parts contain all original elements, without overlap or omission

step3: recursively sort both halves
1. call 'merge_sort()' recursively on the left half
2. call 'merge_sort()' recursively on the right half
3. continue dividing each half until every sublist contains at most one element
4. since a list with at most one element is already sorted, the recursive calls return sorted sublists

step4: merge the two sorted halves
1. create an empty result list to store the merged values
2. initialize 2 position indexes, i = 0 and j = 0, to examine the first unprocessed elements in the left and right lists
3. then, compare left[i] amd right[j]
4. if left[i] is less than or equal to right [j], append left[i] to the result list and increase i by 1
5. otherwise, append right[j] to the result list and increase j by 1
6. repeat the comparison until one of the two lists has no remaining elements
7. append all remaining elements from the left list, if any
8. append all remaining elements from the right list, if any
9. return the merged result list

* when two values are euqal, thale the value from the left list first by using " <= ". These preserves the original relative order of equal elements and makes merge sort stable

step5:complete the sorting process
1. each recursive call returns a sorted sublist
2. merge the sorted sublists level by level until the entire list has been combined into one sorted list
3. return the final list in increasing order
   
Part2: Quick Sort
--------------------------------------------------------------------------------
pivot rule: use the last element of the current subarrays as the pivot. each recursive partition selects the alst element of its own subarray as the pivot.

Partition Method: Lomuto Partition

Step 1: check the base case
1. start with the current subarray boundaries, 'lo' and 'hi'( Here,'hi' represents the last index of the current subarray
2. if lo >= hi, the subarray contains at most one element and is already sorted
3. otherwise, continue with the partition process

step2: choose the pivot
1. select the last element of the current subarray as the pivot : 'pivot = a[hi]'
2. initialize the boundary index: i = lo - 1
3. the index i represents the end of the region containing the values less than or equal to the pivot
4. set the scanning index j to lo. it will move from left to right until hi - 1

During partitioning, maintain these regions:
'a[lo....i]': values less than or equal to the pivot
'a[i+1...j-1]': values greater than the pivot
'a[j...hi-1]': elements not yet examined
'a[hi]': the pivot 






================================================================================
README.md - Problem 3
================================================================================

--------------------------------------------------------------------------------
  Introduction 
--------------------------------------------------------------------------------
The program maintains two heaps to divide the sales amounts into two halves:

'lower_heap': a Max-Heap that stores the smaller half of the sales amount

'upper_heap': a Min-Heap that stores the larger half of the sales amounts

After each new sale is processed, the program inserts the value into the appropriate heap and rebalances the two heaps when necessary. It then calculates and stores the current median.

--------------------------------------------------------------------------------
  Algorithm
--------------------------------------------------------------------------------

step 1: Initialize two heaps
--------------------------------------------------------------------------------
Use the custom Heap implementation from problem2 and extend it to support both a  Max-Heap and a Min-Heap


Create two heaps:

1. lower_heap: a Max-Heap that stores the smaller half of the sales amounts. its root contains the largest value in the lower half.
2. upper_heap: a Min- Heap that stores the larger half of the sales amounts. its root contains the smallest value in the upper half.

The two heaps must maintain the following conditions:
1.Max-Heap: the root of lower_heap must contain the largest value in the lower half
2.Min-Heap: the root of upper_heap must contain the smallest value in the upper half
3.Every value in lower_heap must be less than or equal to every value in upper_heap
4.The number of  values in the two heaps must be euqal, or lower-heap may contain exactly one more value than upper_heap

these conditions ensure that the middle value or the two middle values are always available directly from the roots of the heaps 


step 2: read the input and initialize the result list
--------------------------------------------------------------------------------
1. read the sales amounts from standard input as a single list, preserving their original order
2. initialize an empty 'lower_heap' and an empty 'upper_heap'
3. initialize an empty list called running_medians to store the median after each new sale
4. if the input list is empty, print an empty list and stop the program

step 3: insert each sale into the appropriate Heap
--------------------------------------------------------------------------------
process each sale in its original input order

1. if 'lower_heap' is empty, or the new sale is less than or euqal to the root value of the 'lower_heap', insert it into 'lower_heap'
2. otherwise, insert the new sale into the 'upper_heap'

The root of the Max - Heap represents the largest value in the lower half, while the root of the Min - Heap represents the smallest value in the upper half. Therefore, when comparing the new sale with the root of the 'lower_heap' could determines which half should receive it.

step 4: rebalance the two heaps
--------------------------------------------------------------------------------
After inserting a new sale, check the number of values in both heaps
1. if 'lower_heap' contains more than one additional value compared with 'upper_heap', remove the maxinmum value from 'lower_heap' and insert it into 'upper_heap'
2. if 'upper_heap' contains more values than 'lower_heap', remove the minimum value from 'upper_heap' and insert it into 'lower_heap'
3. continue until the two heaps contain the same number of values, or 'lower_heap' contains exactly one more value

The Order Property is maintained while the Balance Property is restored by shifting the root values between the heaps.

Besides, after rebalancing, both heaps maintain their heap-order features.

step 5: calculate the current median
--------------------------------------------------------------------------------

After rebalacing, calculate the median using the root values of the two heaps

1. if both heaps contain the same number of values, the total number of sale is even, than calculate the average of the two root values:
       " median = (lower_heap.peek()+ upper_heap.peek())/2.0"

2. if 'lower_heap' contains one more value than 'upper_heap', the total number of sale is odd, the median is the root of the 'lower_heap':
      " median = float(lower_heap.peek())

Why Median is O(1)?
--------------------------------------------------------------------------------

The root contain the two middle values when the total number of sales is even,or the middle value when the total number of sales is odd.
Since 'peek()' directly accesses the root of each heap without searching or removing elements, the median can be calculayed in O(1)time without soritng the sales amounts(or using Python's sorting tool)


step 6: store and print the medians
--------------------------------------------------------------------------------
1. append the current median to 'running_medians'
2. continue processing the remaining sales, repeating Step 3-5 after each new sale
3. after all sale have been processed, print the complete 'running_median' list


What must stay true after each sale for the median to be available in O(1) time?
--------------------------------------------------------------------------------

After each sale is inserted and the two heaps are rebalanced, both heaps must maintain their respective heap - order properties, that is, all values in lower_heap must be less than or equal to all values in upper_heap, and lower_heap must contain either the same values as upper_heap or exactly one more value. These conditions ensure that the median is always available directly from the root values of the two heaps in O(1) time, without sorting the sales amounts.


--------------------------------------------------------------------------------
 Interesting aspects
--------------------------------------------------------------------------------
1.The Max-Heap is created by extending the original Heap class and modifying the bubbling up and bubbling down comparisons.

2.All values in the Max-Heap must be less than or equal to all values in the Min-Heap. Their sizes must also remain equal, or the Max-Heap may contain exactly one more value than the Min-Heap.

3.After each sale, the program checks the sizes of both heaps and moves the root value from one heap to the other when rebalancing is needed. The median can then be obtained directly from the root values without sorting the sales amounts or maintaining a sorted list.

--------------------------------------------------------------------------------
 How to run
--------------------------------------------------------------------------------

python3 HW6/problem3/problem3.py < HW6/problem3/problem3Resource/median_input1.txt
python3 HW6/problem3/problem3.py < HW6/problem3/problem3Resource/median_input2.txt
python3 HW6/problem3/problem3.py < HW6/problem3/problem3Resource/median_input3.txt
python3 HW6/problem3/problem3.py < HW6/problem3/problem3Resource/median_input4.txt
python3 HW6/problem3/problem3.py < HW6/problem3/problem3Resource/median_input5.txt
python3 HW6/problem3/problem3.py < HW6/problem3/problem3Resource/median_input6.txt
python3 HW6/problem3/problem3.py < HW6/problem3/problem3Resource/median_input7.txt
python3 HW6/problem3/problem3.py < HW6/problem3/problem3Resource/median_input8.txt
python3 HW6/problem3/problem3.py < HW6/problem3/problem3Resource/median_input9.txt
python3 HW6/problem3/problem3.py < HW6/problem3/problem3Resource/median_input10.txt
python3 HW6/problem3/problem3.py < HW6/problem3/problem3Resource/median_input11.txt


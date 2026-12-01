================================================================================
README.md - Homework_7
================================================================================

--------------------------------------------------------------------------------
Problem_1: Introduction
--------------------------------------------------------------------------------
This problem implements 3 comparison - based soritng algorithms: merge sort, quick sort, and insertion sort. each algorithm is implemented in a separate Python program.

The program read integer values from an input file specified through a command - line argument and arrange the values in increasing order. Each program prints the original input followed by the sorted result.

The test data include negative integers and repeated values.

--------------------------------------------------------------------------------
Problem_1: Algorithm
--------------------------------------------------------------------------------

Part 1: Merge Sort
--------------------------------------------------------------------------------
step 1: check the base case
--------------------------------------------------------------------------------
1. check the length of the input list
2. if the list contains zero or one element, return it directly as it is already sorted
3. otherwise, continue to divide the list into smaller parts

step2: divide the list into two halves
--------------------------------------------------------------------------------
1. calculate the middle position of the list: "mid = len(values) // 2 "
2. divide the list into two consecutive parts:
   2.1 left half: " values[:mid] "
   2.2 right half: " values[mid:] "
3. these two parts contain all original elements, without overlap or omission

step3: recursively sort both halves
--------------------------------------------------------------------------------
1. call 'merge_sort()' recursively on the left half
2. call 'merge_sort()' recursively on the right half
3. continue dividing each half until every sublist contains at most one element
4. since a list with at most one element is already sorted, the recursive calls return sorted sublists

step4: merge the two sorted halves
--------------------------------------------------------------------------------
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
--------------------------------------------------------------------------------
1. each recursive call returns a sorted sublist
2. merge the sorted sublists level by level until the entire list has been combined into one sorted list
3. return the final list in increasing order
   
Part2: Quick Sort
--------------------------------------------------------------------------------
pivot rule: use the last element of the current subarrays as the pivot. each recursive partition selects the alst element of its own subarray as the pivot.

Partition Method: Lomuto Partition

Step 1: check the base case
--------------------------------------------------------------------------------
1. start with the current subarray boundaries, 'lo' and 'hi'( Here,'hi' represents the last index of the current subarray
2. if 'lo >= hi', the subarray contains at most one element and is already sorted
3. otherwise, continue with the partition process

step2: choose the pivot
--------------------------------------------------------------------------------
1. select the last element of the current subarray as the pivot : 'pivot = a[hi]'
2. initialize the boundary index: i = lo - 1 ('i' is used to record the last position of the region that is less than or equal to Pivot)
3. the index i represents the end of the region containing the values less than or equal to the pivot
4. set the scanning index j to lo. it will move from left to right until hi - 1. ( Here, 'j' move rightward from 'lo' until 'hi - 1', checking the elements to the left of the pivot one by one)

During partitioning, maintain these regions:
1. 'a[lo:i]': values less than or equal to the pivot
2. 'a[i+1:j-1]': values greater than the pivot
3. 'a[j:hi-1]': elements not yet examined
4. 'a[hi]': the pivot 

step3: partition the subarray
--------------------------------------------------------------------------------
1. use 'j' to examine each element from lo to hi - 1
2. if a[j] is less than or equal to the pivot:
   2.1 increase i by 1
   2.2 swap a[i] and a[j]
   2.3 this movees the curretn value into the region containing values less than or equal to the pivot
3. if a[j] is greater than the pivot, leave it in place and continue scanning
4. repeat until all elements before the pibvot have been examined

step4: place the pivot in its fianl position
--------------------------------------------------------------------------------
1. after the scanning process is complete, swap a [i+1] with a[hi]
2. this moves the pivot between the two partitioned regions
3. all values to its left are less than or equal to the pivot, and all values to its right are greater than the pivot
4. the pivot is now in its final sorted position
5. set p = i+1 and return this pivot position

step5: recursively sort the left and right parts
--------------------------------------------------------------------------------
1. call quick_sort(a, lo, p-1) to sort the left subarray
2. call quick_sort(a, p+1, hi) to sort the right subarray
3. avoid including the pivot in either recursive call because it is already in its final position
4. continue partitioning and sorting the smaller subarrays until each subarray contains at most one element

step6:complete the sorting process
--------------------------------------------------------------------------------
1. when all recursive calls reach the base case, every element is in its correct position
2. the complete list is sorted in increasing order without requiring a separate merge step
3. return or print the sorted list

the partition comparison uses "<=", so values equal to the pivot are palced in the left partition. This allows repeated values to be handled correctly.

Part3:Insertion Sort
--------------------------------------------------------------------------------
step1 : initialize the sorted portion
--------------------------------------------------------------------------------
1. treat the first element of the list as an initially sorted portion
2. start processing from index i=1
3. at the beginning of the each iteration, the portion 'a[0:i-1]' must contain the original first i elements in sorted order

step2: select the next key
--------------------------------------------------------------------------------
1. select the current element as the key: 'key = a[i]'
2. set the comparison index to the element immediately before the key: j = i-1
3. the key will be inserted into its correct position within the already sorted portion

step3: compare the key with the sorted portion
--------------------------------------------------------------------------------
1. compare 'a[j]' with the key while 'j >= 0 and a[j] > key'
2. if a[j] is greater than the key, move that element one position to the right: a[j+1] = a[j]
3. decrease j by 1 to examine the previous element
4. continue shifting larger elements to the right until a value less than or equal to the key is found,or j moves before the beginning of the list 

step4: insert the key into the correct position
--------------------------------------------------------------------------------
1. after the shifting process stops, the position j+1 is the correct insertion position
2. place the key into the available position: 'a[j+1] = key'
3. the sorted portion now contains one more element and remains in increasing order

step5: repeat until the entire list is sorted
--------------------------------------------------------------------------------
1. increase i by 1 and select the next element as the key
2. repeat the comparison, shifting , and insertion process
3. continue until every element has been inserted into the sorted portion
4. when i reaches the end of the list, the entire list is sorted in increasing order

*The program shifts elements only when they are strictly greater than the key. Equal elements are not moved past one another, so insertion sort is stable.

--------------------------------------------------------------------------------
Problem_1: Interesting Aspects
--------------------------------------------------------------------------------
Merge Sort: Implements the divide-and-conquer approach by recursively dividing the list into smaller sublists and merging the sorted sublists. The merging process preserve the relative order of equal elements.

Quick sort:uses the last element of the current subarrays as the pivot and applies the Lomuto partition scheme. Elements less than or equal to the pivot are placed on the left, while larger elements are placed on the right

Insertion Sort: Maintains a sorted portion of the list and inserts each new element into its correct position by shifting larger elements to the right


--------------------------------------------------------------------------------
Problem_1: How to run
--------------------------------------------------------------------------------

Merge Sort
--------------------------------------------------------------------------------
python3 Homework7/Problem1/merge_sort.py Homework7/Problem1/Inputs/small.txt
python3 Homework7/Problem1/merge_sort.py Homework7/Problem1/Inputs/medium.txt
python3 Homework7/Problem1/merge_sort.py Homework7/Problem1/Inputs/large.txt

Quick Sort
--------------------------------------------------------------------------------
python3 Homework7/Problem1/quick_sort.py Homework7/Problem1/Inputs/small.txt
python3 Homework7/Problem1/quick_sort.py Homework7/Problem1/Inputs/medium.txt
python3 Homework7/Problem1/quick_sort.py Homework7/Problem1/Inputs/large.txt

Insertion Sort
--------------------------------------------------------------------------------
python3 Homework7/Problem1/insertion_sort.py Homework7/Problem1/Inputs/small.txt
python3 Homework7/Problem1/insertion_sort.py Homework7/Problem1/Inputs/medium.txt
python3 Homework7/Problem1/insertion_sort.py Homework7/Problem1/Inputs/large.txt


--------------------------------------------------------------------------------
Problem_2_Radix_Sort: Introduction
--------------------------------------------------------------------------------

This problem implements Radix Sort to arrange non-negative integers in increasing order.

The program uses Base 10, with ten buckets representing the decimal digits from 0 to 9. It processes the digits from the least significant position to the most significant position, using a stable bucket-based sorting pass for each digit position

The program reads non-negative integers from an input file specified through a command-line argument, prints the original input values, and then prints the sorted result.

--------------------------------------------------------------------------------
Problem_2: Algorithm
--------------------------------------------------------------------------------

Radix choice:
use Base 10, which requires ten buckets representing the decimal digits from 0 to 9

step1: determine the number of digit passes
--------------------------------------------------------------------------------
1. check whether the input list is empty. if it is empty, return an empty sorted list.
2. find the maximum value in the input list
3. determine the number of decimal digits in the maximum value. this determines the total number of digits passes required

The number of digit passes is determined by the largest input value becauuse all smaller values can be treated as having leading zeros
for instance, if the input contains 7,42 and 9001, treat them as 0007,0042 and 9001 for the purpose of digit processing. four passes are required: ones,tens hundreds, and thousands

step2: initialize the digits pass
--------------------------------------------------------------------------------
1. start with the original input list as the current list to be processed
2. set the digit position index k = 0, representing the ones digit
3. prepare ten empty buckets, form Bucket 0 to Bucket 9, for the current digit pass.
4. each bucket stores the integers whose current digit matches the bucket number.

step3: extract the current digit and distribute the values
--------------------------------------------------------------------------------
1. examine each integer in the current list from left to right, preserving its existing order.
2. extract the digit at the current position using: "digit = (value // (10 ** k)) % 10
3. use the extracted digit to determine the corresponding bucket
4. append the entire integer to that bucket: buckets[digit].append(value)
5. continue until every integer in the current list has been palced into one of the ten buckets

for example, when k = 0, the extracted digit is the ones digit. When k = 1, it is  the tens digit. when k = 2, it is the hundreds digit

step4: collect the buckets in increasing order
--------------------------------------------------------------------------------
1. create an empty list to store the values after the current digit pass
2. visit the buckets in increasing order, from Bucket 0 to Bucket 9
3. append all values from each bucket to the result list, preserving their original order within that bucket
4. replace the current list with the newly collected list

This process sorts the current list by the digit at the selected position while preserving the relative order of values with the same digit

step5: repeat for the remaining digit positions
--------------------------------------------------------------------------------
1. increase the digit position index k by 1
2. if more digit positions remain, create ten new empty buckets
3. repeat the digit extraction, distribution, and collection processes using the current list produced by the previous pass
4. continue from the ones digit toward the tens, hundreds, and higher digit positions
5. stop after all digit positions of the previous pass as its input value hanve been processed

each pass uses the result of the previous pass as its input rather than returning to the original list

step6: return the sorted result
--------------------------------------------------------------------------------
1. after the final pass, the current list is sorted in increasing numerical order
2. return the completed sorted list
3. print the sorted values after the original input values

Stability: why each digit pass must be stable
--------------------------------------------------------------------------------
each digit pass must preserve the relative order of integers that have the sam digit at the current position

the algorithm achieves stability by:
1. examing the current list from left to right
2. appending each integer to its corresponding bucket in the order it is encountered
3. collectiong the buckets from Bucket 0 to Bucket 9 without changing the order of values inside each bucket

each pass builds on the ordering established by the previous, less significant digit passes.

for instance, 329 and 355, after processing the ten digit, 329 appears before 355 because its tens digit is smaller. When processing the hundreds digit, both integers have the same digit,3. A stable pass keeps 329 before 355, preserving the ordering established by the previous pass. without stability, the order established by earlier digit passes could be lost, resulting in an incorrectly sorted list


--------------------------------------------------------------------------------
Problem_2: Interesting Aspects
--------------------------------------------------------------------------------
Radix Sort: processes integer digits from right to left, starting with the ones digit and moving toward the most significant digit

Base 10: uses ten separate buckets, correspoding to digit values 0 through 9, to distribute and collect the integers during each pass.

Each digit pass is stable as the program scans the current list from left to right and appends values to their corresponding buckets. The buckets are then collected in digit order while preserving the order of elements within each bucket.

Different digit lengths: Integer with fewer digits are handled as if they had leading zeros. This allows numbers with different numbers of digits to be processed consistently

--------------------------------------------------------------------------------
Problem_2: How to run
--------------------------------------------------------------------------------
python3 Homework7/problem2/radix_sort.py Homework7/problem2/Inputs/small.txt
python3 Homework7/problem2/radix_sort.py Homework7/problem2/Inputs/medium.txt
python3 Homework7/problem2/radix_sort.py Homework7/problem2/Inputs/large.txt


--------------------------------------------------------------------------------
Problem_3: Introduction
--------------------------------------------------------------------------------
This problem implements the Gale-Shapley algorithm to solve the Stable Matching problem using a men-proposing approach.

The program matches n men with n women based on their preference lists. Each man ranks all women in order of preference, and each woman ranks all men in the same way.

The algorithm uses deferred acceptance: men propose to women in their preference order, while women accept or reject proposals based on their own rankings. The process continues until every participant has exactly one partner and the resulting matching is stable.

The program reads the preference lists from an input file specified through a command-line argument. It prints the original input followed by the final matching, with couples listed in the same order that the women appear in the input file.

--------------------------------------------------------------------------------
Problem_3: Algorithm
--------------------------------------------------------------------------------

Data Structures Used
--------------------------------------------------------------------------------
the gale-shapely algorithm uses the following data structures:

1. Men's preference lists ('men_preferences')
use a dictionary to store each man's preference list. The man's name is the key, and the value is a list of women's names ordered from most preferred to least preferred.

2. Women's Ranking tables(' women_rank')
use a dictionary of dictionaries to store each woman's ranking of all men. for each woman, the ranking table maps a man's name to his position on her preference list. A smaller position means that she prefers that man more.
these ranking tables are built before the main loop. thay allow the program to compare two men's rankings in constant time without searching through a preference list

3. next proposal positions('next_proposal')
use a dictionary to store the next position in each man's preference list. this position identifies the next woman he has not proposed yet. the position increases after every proposal, ensuring that a man never proposes to the same woman twice

4. current matches('man_partner' and 'woman_partner')
use two dictionaries to keep track of the current matching:
'man_partner' maps each man to his current partner, or 'None' if he is unmatched
'woman_partner' maps each woman to her current partner, or 'None' she is unmatched

updating both dictionaries keeps the matching consistent and ensures that no person is assigned to more than one partner
the men's and the women's names are stored in separate dictionaries. therefore, the same name can appears once ineach group without cuasing a conflict. Names must still be unique within each group

5. unmatched men('free_men')
use a Python list  as a stack to store men who are currently unmatched. use 'append()' to add a man and 'pop()' to remove the next man to propose. both operations take constant time when used at the end of the list

Algorithm
--------------------------------------------------------------------------------
step1: initialize the matching
--------------------------------------------------------------------------------
start with every man and every woman unmatched. initialize 'man_partner' and 'woman_partner' with 'None' for every person. set each man's next proposal position to 0, and place all men into the 'free_men' stack

step2:select an unmatched man and make a proposal
--------------------------------------------------------------------------------
while the 'free_men' stack is not empty,remove one unmatched man from the stack

use his next proposal position to find the highest-ranked woman on his preference list whom he has not proposed to yet. increase his next proposal position immediately after selecting her, so he will not propose to her again

step3: handle a proposal to an unmatched woman
--------------------------------------------------------------------------------
if the woman has no current partner, she accepts the proposal

update'man_partner' and 'woman_partner' to record their engagement. the man is no longer unmatched and does not need to be added back to this stack

step4: Handle a proposal to an already matched woman
--------------------------------------------------------------------------------
If the woman already has a partner, use her ranking table to compare the new man with her current partner

If she prefers the new man, she accepts the new proposal. her previous partner becomes unmatched and is added back to 'free_men'. update both matching dictionaries to record the new pair

Otherwise, she rejects the new proposal. the new man remains unmatched and is added back to 'free_men' so that he ca propose to the next woman on his preference list.

A woman who is already matched never becomes unmatched. she only changes partners when she receives a proposal from a man she prefers more than her current partner

step5: repeat until no unmathced men remain
--------------------------------------------------------------------------------
continue selecting unmatched men and processing their proposals until the 'free_men' stack is empty

each man proposes to women in his preference order and never proposes to the same woman twice. since there are equal numbers of men and women and evry person ranks all members of the opposite group, the algorithm finishes with a perfect matching in which everyone has exactly one partner

step6:output the final matching
--------------------------------------------------------------------------------
print the original input first. then print the final matching, one couple per line, in the form:
<man> <woman>

iterate through the wmen in the same order in which thwy appear in the  input file, for each woman, use' woman_partner' to find and print her matched man.

why the final matching is stable
--------------------------------------------------------------------------------
A matching is stabke if there is no blockong pair: an unmatched man and woman who would both prefer each other over their current partners

suppose a bloking pair(M,W) exists in the final matching. this means that M prefers W to his final partner.

Because each man proposes to women in order from most prefered to least preferred, M must have proposed to W before proposing to his final partner.

Therefore, W must have rejected M, either immediately or later when she accepted a proposal from a man she preferred more.

After accepting a proposal, a woman never becomes unmatched and only changes partners when she receives a proposal from someone she prefers more. therefore, her final partner must be ranked higher than M on her preference list.

This contracdicts the assumption that W prefers M to her final partner

Therefore, no blocking pair can exist, and the final matching produced by the gale-shapley algorithm is stable

--------------------------------------------------------------------------------
Problem_3: Interesting Aspects
--------------------------------------------------------------------------------

Men-Proposing Gale-Shapley Algorithm: Men propose to women in order from most preferred to least preferred. A man never proposes to the same woman more than once.

Deferred Acceptance: A woman accepts a proposal if she is currently unmatched. If she already has a partner, she compares the new proposer with her current partner and keeps the one she prefers more. A previously matched woman only trades up.

Data Structures: Uses dictionaries to store men's preference lists, women's ranking tables, and current matching relationships. A separate dictionary records each man's next proposal position.

Unmatched Men: Uses a Python list as a stack to keep track of unmatched men. The append() and pop() operations are used to manage the proposals.

--------------------------------------------------------------------------------
Problem_3: How to run
--------------------------------------------------------------------------------

10 men and 10 women:
python3 Homework7/problem3/stable_matching.py Homework7/problem3/Inputs/marraige_ten.txt

100 men and 100 women:
python3 Homework7/problem3/stable_matching.py Homework7/problem3/Inputs/marriage_hundred.txt > /tmp/marriage_hundred_output.txt

1000 men and 1000 women:
python3 Homework7/problem3/stable_matching.py Homework7/problem3/Inputs/marraige_thousand.txt > /tmp/marraige_thousand_output.txt

Invalid Input Test:
python3 Homework7/problem3/stable_matching.py Homework7/problem3/Inputs/badInput.txt




















   




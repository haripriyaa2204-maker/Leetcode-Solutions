LeetCode 643 – Maximum Average Subarray Language: Python3 Topic: Arrays / Sliding window

Intuition:We need to find the maximum average of any contiguous subarray of size k. Since the size of the window is fixed,
we can use the sliding window technique to avoid calculating the sum repeatedly. .

Approach:First, calculate the sum of the first k elements. Then slide the window one position at a time by adding the new element and removing the element
that goes out of the window. Keep track of the maximum window sum. Finally, divide the maximum sum by k to get the maximum average..

Complexity: Time Complexity: O(n) Space Complexity: O(1)

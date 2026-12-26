NOT A LEETCODE PROBLEM 
Topic: Sliding Window – Fixed Size
Approach:
- Use deque to store indices of negative elements.
- Remove expired indices from the front.
- The front index gives the first negative number.
- If deque is empty, append 0.
Why Deque?
Efficient insertion and deletion from both ends in O(1).
Time Complexity: O(n)
SPace Complexity: O(n)

# DSA Question Bank: Beginner → Advanced

Every question carries a tag in the form **`[Topic | Level | Domain]`**.

- **Level:** Beginner → Intermediate → Advanced → Expert
- **Domain:** `General`, `Web`, `Security`, `DataSci`, `Embedded`
- **ID prefixes:** `BEG` Beginner · `INT` Intermediate · `ADV` Advanced (general) · `WEB` · `SEC` · `DS` (Data Science) · `EMB` (Embedded) · `CAP` Capstone

> Tip: For each question, state the brute force, then the optimal approach, then time/space complexity, then edge cases.

## Table of Contents
1. [Beginner](#1-beginner)
2. [Intermediate](#2-intermediate)
3. [Advanced (Core Topics)](#3-advanced-core-topics)
4. [Advanced: Web Development](#4-advanced-web-development)
5. [Advanced: Cybersecurity](#5-advanced-cybersecurity)
6. [Advanced: Data Science](#6-advanced-data-science)
7. [Advanced: Embedded Development](#7-advanced-embedded-development)
8. [Capstone / System-Level Problems](#8-capstone--system-level-problems)
9. [Topic Index](#9-topic-index)

---

## 1. Beginner

### Complexity Analysis
- **BEG-1** `[Complexity Analysis | Beginner | General]` Determine the time complexity of nested loops where the inner loop runs `i` times for each `i` in `1..n`.
- **BEG-2** `[Complexity Analysis | Beginner | General]` Compare O(n log n) and O(n²) for n = 10⁶. Which is practical and why?
- **BEG-3** `[Complexity Analysis | Beginner | General]` Explain amortized O(1) append for a dynamic array. Show the doubling argument.
- **BEG-4** `[Complexity Analysis | Beginner | General]` Find the space complexity of a recursive Fibonacci with and without memoization.

### Math & Number Basics
- **BEG-5** `[Math | Beginner | General]` Check whether a number is prime in O(√n).
- **BEG-6** `[Math | Beginner | General]` Compute GCD using Euclid's algorithm; derive LCM from it.
- **BEG-7** `[Math | Beginner | General]` Reverse the digits of an integer, handling overflow for 32-bit signed ints.
- **BEG-8** `[Math | Beginner | General]` Check if a number is an Armstrong number.
- **BEG-9** `[Math | Beginner | General]` Print all primes up to n using the Sieve of Eratosthenes.
- **BEG-10** `[Math | Beginner | General]` Compute `x^n` using fast exponentiation.
- **BEG-11** `[Math | Beginner | General]` Convert a decimal number to binary without built-ins.

### Bit Manipulation
- **BEG-12** `[Bit Manipulation | Beginner | General]` Check whether a number is a power of two.
- **BEG-13** `[Bit Manipulation | Beginner | General]` Count set bits (Brian Kernighan's algorithm).
- **BEG-14** `[Bit Manipulation | Beginner | General]` Swap two integers without a temp variable.
- **BEG-15** `[Bit Manipulation | Beginner | Embedded]` Set, clear, toggle, and test the k-th bit of a register value.
- **BEG-16** `[Bit Manipulation | Beginner | General]` Find the single non-duplicated number in an array where all others appear twice.

### Arrays
- **BEG-17** `[Arrays | Beginner | General]` Find the largest and second largest element in one pass.
- **BEG-18** `[Arrays | Beginner | General]` Reverse an array in place.
- **BEG-19** `[Arrays | Beginner | General]` Rotate an array by k positions (three-reversal method).
- **BEG-20** `[Arrays | Beginner | General]` Check if an array is sorted (ascending or descending).
- **BEG-21** `[Arrays | Beginner | General]` Remove duplicates from a sorted array in place.
- **BEG-22** `[Arrays | Beginner | General]` Move all zeros to the end while preserving order of non-zero elements.
- **BEG-23** `[Arrays | Beginner | General]` Find the missing number in `1..n` (sum, XOR, and cyclic-sort approaches).
- **BEG-24** `[Arrays | Beginner | General]` Merge two sorted arrays into one sorted array.
- **BEG-25** `[Arrays | Beginner | General]` Find the maximum subarray sum (Kadane's algorithm).
- **BEG-26** `[Arrays | Beginner | General]` Find the majority element (Boyer-Moore voting).

### Strings
- **BEG-27** `[Strings | Beginner | General]` Check if a string is a palindrome, ignoring non-alphanumerics and case.
- **BEG-28** `[Strings | Beginner | General]` Count vowels, consonants, digits, and spaces.
- **BEG-29** `[Strings | Beginner | General]` Check whether two strings are anagrams.
- **BEG-30** `[Strings | Beginner | General]` Find the first non-repeating character.
- **BEG-31** `[Strings | Beginner | General]` Reverse words in a sentence.
- **BEG-32** `[Strings | Beginner | General]` Implement `atoi` with whitespace, sign, and overflow handling.
- **BEG-33** `[Strings | Beginner | General]` Compress a string (`aaabb` → `a3b2`).
- **BEG-34** `[Strings | Beginner | General]` Find the longest common prefix of an array of strings.

### Hashing Basics
- **BEG-35** `[Hash Tables | Beginner | General]` Two Sum using a hash map.
- **BEG-36** `[Hash Tables | Beginner | General]` Detect duplicates in an array.
- **BEG-37** `[Hash Tables | Beginner | General]` Count the frequency of each word in a text.
- **BEG-38** `[Hash Tables | Beginner | General]` Check if two arrays are equal as multisets.
- **BEG-39** `[Hash Tables | Beginner | General]` Group anagrams together.

### Searching & Sorting Basics
- **BEG-40** `[Searching | Beginner | General]` Implement linear search and binary search (iterative and recursive).
- **BEG-41** `[Sorting | Beginner | General]` Implement bubble, selection, and insertion sort. When is insertion sort best?
- **BEG-42** `[Searching | Beginner | General]` Find the first and last occurrence of a target in a sorted array.
- **BEG-43** `[Searching | Beginner | General]` Compute integer square root using binary search.
- **BEG-44** `[Sorting | Beginner | General]` Sort an array of 0s, 1s, and 2s (Dutch National Flag).

### Recursion Basics
- **BEG-45** `[Recursion | Beginner | General]` Compute factorial, Fibonacci, and sum of digits recursively.
- **BEG-46** `[Recursion | Beginner | General]` Print all subsets of a set.
- **BEG-47** `[Recursion | Beginner | General]` Solve Tower of Hanoi and prove 2ⁿ−1 moves.
- **BEG-48** `[Recursion | Beginner | General]` Generate all permutations of a string.
- **BEG-49** `[Recursion | Beginner | General]` Check for palindrome recursively.

### Linked List Basics
- **BEG-50** `[Linked List | Beginner | General]` Implement a singly linked list with insert, delete, search.
- **BEG-51** `[Linked List | Beginner | General]` Reverse a linked list iteratively and recursively.
- **BEG-52** `[Linked List | Beginner | General]` Find the middle node using slow/fast pointers.
- **BEG-53** `[Linked List | Beginner | General]` Merge two sorted linked lists.
- **BEG-54** `[Linked List | Beginner | General]` Delete the n-th node from the end.
- **BEG-55** `[Linked List | Beginner | General]` Detect a cycle (Floyd's algorithm).

### Stack & Queue Basics
- **BEG-56** `[Stack | Beginner | General]` Implement a stack using an array and using a linked list.
- **BEG-57** `[Stack | Beginner | General]` Validate balanced parentheses.
- **BEG-58** `[Stack | Beginner | General]` Evaluate a postfix expression.
- **BEG-59** `[Queue | Beginner | General]` Implement a queue using two stacks.
- **BEG-60** `[Queue | Beginner | General]` Implement a circular queue with fixed capacity.
- **BEG-61** `[Stack | Beginner | General]` Design a stack that returns the minimum in O(1).

### Trees Basics
- **BEG-62** `[Binary Tree | Beginner | General]` Implement inorder, preorder, and postorder traversals (recursive and iterative).
- **BEG-63** `[Binary Tree | Beginner | General]` Compute the height and number of nodes of a binary tree.
- **BEG-64** `[Binary Tree | Beginner | General]` Level-order traversal using a queue.
- **BEG-65** `[Binary Tree | Beginner | General]` Check whether two trees are identical.
- **BEG-66** `[Binary Tree | Beginner | General]` Mirror (invert) a binary tree.
- **BEG-67** `[BST | Beginner | General]` Insert, search, and delete in a BST.
- **BEG-68** `[BST | Beginner | General]` Validate whether a tree is a BST.

### Matrix Basics
- **BEG-69** `[Matrix | Beginner | General]` Transpose a matrix; rotate it 90° in place.
- **BEG-70** `[Matrix | Beginner | General]` Print a matrix in spiral order.
- **BEG-71** `[Matrix | Beginner | General]` Search in a row-wise and column-wise sorted matrix.
- **BEG-72** `[Matrix | Beginner | General]` Set matrix rows and columns to zero if an element is zero (O(1) extra space).

### Graph Basics
- **BEG-73** `[Graphs | Beginner | General]` Represent a graph via adjacency list and adjacency matrix; compare space and lookup cost.
- **BEG-74** `[Graphs | Beginner | General]` Implement BFS and DFS.
- **BEG-75** `[Graphs | Beginner | General]` Count connected components.
- **BEG-76** `[Graphs | Beginner | General]` Detect a cycle in an undirected graph.

### Beginner Domain Warm-ups
- **BEG-77** `[Hash Tables | Beginner | Web]` Build a URL shortener's core mapping (short code ↔ URL). Handle collisions.
- **BEG-78** `[Strings | Beginner | Web]` Parse a query string (`a=1&b=2&a=3`) into a map supporting repeated keys.
- **BEG-79** `[Stack | Beginner | Web]` Implement browser back/forward history using two stacks.
- **BEG-80** `[Strings | Beginner | Security]` Check password strength rules (length, classes, no repeated runs) in O(n).
- **BEG-81** `[Strings | Beginner | Security]` Implement a Caesar cipher and a brute-force breaker.
- **BEG-82** `[Bit Manipulation | Beginner | Security]` Implement XOR encryption/decryption with a repeating key.
- **BEG-83** `[Arrays | Beginner | DataSci]` Compute mean, median, and mode of a list without library helpers.
- **BEG-84** `[Arrays | Beginner | DataSci]` Normalize an array to [0, 1] (min-max) and to z-scores.
- **BEG-85** `[Hash Tables | Beginner | DataSci]` Build a frequency table and a cumulative frequency distribution.
- **BEG-86** `[Arrays | Beginner | Embedded]` Implement a fixed-size moving average over sensor readings.
- **BEG-87** `[Queue | Beginner | Embedded]` Implement a ring buffer for UART RX with no dynamic allocation.
- **BEG-88** `[Bit Manipulation | Beginner | Embedded]` Pack four 8-bit values into a 32-bit word and unpack them (mind endianness).
- **BEG-89** `[Bit Manipulation | Beginner | Embedded]` Reverse bits in a byte; compute parity.

---

## 2. Intermediate

### Two Pointers & Sliding Window
- **INT-1** `[Two Pointers | Intermediate | General]` 3Sum: find all unique triplets summing to zero.
- **INT-2** `[Two Pointers | Intermediate | General]` Container with most water.
- **INT-3** `[Two Pointers | Intermediate | General]` Trapping rain water (two-pointer and stack versions).
- **INT-4** `[Sliding Window | Intermediate | General]` Longest substring without repeating characters.
- **INT-5** `[Sliding Window | Intermediate | General]` Minimum window substring containing all chars of `t`.
- **INT-6** `[Sliding Window | Intermediate | General]` Maximum of every window of size k (monotonic deque).
- **INT-7** `[Sliding Window | Intermediate | General]` Longest subarray with at most k distinct integers.
- **INT-8** `[Sliding Window | Intermediate | General]` Smallest subarray with sum ≥ target.
- **INT-9** `[Sliding Window | Intermediate | General]` Find all anagram start indices of `p` in `s`.

### Prefix Sums & Difference Arrays
- **INT-10** `[Prefix Sum | Intermediate | General]` Subarray sum equals k (with negatives).
- **INT-11** `[Prefix Sum | Intermediate | General]` Product of array except self, without division.
- **INT-12** `[Prefix Sum | Intermediate | General]` Longest subarray with equal 0s and 1s.
- **INT-13** `[Difference Array | Intermediate | General]` Apply many range-increment updates, then output the final array.
- **INT-14** `[Prefix Sum | Intermediate | General]` 2D prefix sums: answer rectangle-sum queries in O(1).
- **INT-15** `[Prefix Sum | Intermediate | General]` Count subarrays whose sum is divisible by k.

### Hashing
- **INT-16** `[Hash Tables | Intermediate | General]` Longest consecutive sequence in O(n).
- **INT-17** `[Hash Tables | Intermediate | General]` Top K frequent elements.
- **INT-18** `[Hash Tables | Intermediate | General]` Design a hash map from scratch with chaining and resizing.
- **INT-19** `[Hash Tables | Intermediate | General]` Implement open addressing with linear probing; handle deletions with tombstones.
- **INT-20** `[Hash Tables | Intermediate | General]` Four-sum count from four arrays (A+B+C+D = 0).
- **INT-21** `[Hash Tables | Intermediate | General]` Isomorphic strings and word pattern matching.

### Sorting & Binary Search
- **INT-22** `[Sorting | Intermediate | General]` Implement merge sort and count inversions.
- **INT-23** `[Sorting | Intermediate | General]` Implement quicksort with randomized pivot and 3-way partition.
- **INT-24** `[Sorting | Intermediate | General]` Counting sort, radix sort, bucket sort: when to use each?
- **INT-25** `[Sorting | Intermediate | General]` Quickselect: k-th largest element in expected O(n).
- **INT-26** `[Sorting | Intermediate | General]` Merge overlapping intervals.
- **INT-27** `[Binary Search | Intermediate | General]` Search in a rotated sorted array (with and without duplicates).
- **INT-28** `[Binary Search | Intermediate | General]` Find the peak element.
- **INT-29** `[Binary Search | Intermediate | General]` Binary search on answer: Koko eating bananas.
- **INT-30** `[Binary Search | Intermediate | General]` Split array largest sum (painter's partition).
- **INT-31** `[Binary Search | Intermediate | General]` Median of two sorted arrays in O(log(min(m,n))).
- **INT-32** `[Binary Search | Intermediate | General]` Allocate minimum pages / aggressive cows.

### Linked Lists
- **INT-33** `[Linked List | Intermediate | General]` Find the start of a cycle and its length.
- **INT-34** `[Linked List | Intermediate | General]` Reverse nodes in k-groups.
- **INT-35** `[Linked List | Intermediate | General]` Add two numbers represented as linked lists.
- **INT-36** `[Linked List | Intermediate | General]` Copy a list with random pointers in O(1) extra space.
- **INT-37** `[Linked List | Intermediate | General]` Find the intersection node of two lists.
- **INT-38** `[Linked List | Intermediate | General]` Sort a linked list in O(n log n) with O(1) extra space.
- **INT-39** `[Linked List | Intermediate | General]` Check if a linked list is a palindrome.
- **INT-40** `[Linked List | Intermediate | General]` Implement a doubly linked list and an LRU cache on top of it.

### Stack, Queue, Deque, Monotonic Structures
- **INT-41** `[Monotonic Stack | Intermediate | General]` Next greater element I and II (circular).
- **INT-42** `[Monotonic Stack | Intermediate | General]` Largest rectangle in a histogram.
- **INT-43** `[Monotonic Stack | Intermediate | General]` Daily temperatures; stock span.
- **INT-44** `[Stack | Intermediate | General]` Basic calculator with parentheses and precedence.
- **INT-45** `[Stack | Intermediate | General]` Decode string (`3[a2[c]]`).
- **INT-46** `[Stack | Intermediate | General]` Remove k digits to form the smallest number.
- **INT-47** `[Queue | Intermediate | General]` Implement a stack using queues.
- **INT-48** `[Deque | Intermediate | General]` Implement a deque with a circular buffer.
- **INT-49** `[Queue | Intermediate | General]` Sliding window median with two heaps or an order-statistic structure.

### Recursion & Backtracking
- **INT-50** `[Backtracking | Intermediate | General]` N-Queens (count and print).
- **INT-51** `[Backtracking | Intermediate | General]` Sudoku solver.
- **INT-52** `[Backtracking | Intermediate | General]` Combination sum I, II, III (with and without duplicates).
- **INT-53** `[Backtracking | Intermediate | General]` Generate valid parentheses.
- **INT-54** `[Backtracking | Intermediate | General]` Word search in a grid.
- **INT-55** `[Backtracking | Intermediate | General]` Palindrome partitioning.
- **INT-56** `[Backtracking | Intermediate | General]` Letter combinations of a phone number.
- **INT-57** `[Backtracking | Intermediate | General]` Permutations with duplicates, avoiding repeated results.
- **INT-58** `[Backtracking | Intermediate | General]` Rat in a maze with all paths.

### Greedy
- **INT-59** `[Greedy | Intermediate | General]` Activity selection / maximum non-overlapping intervals.
- **INT-60** `[Greedy | Intermediate | General]` Jump game I and II.
- **INT-61** `[Greedy | Intermediate | General]` Gas station circular tour.
- **INT-62** `[Greedy | Intermediate | General]` Fractional knapsack; prove why greedy fails for 0/1.
- **INT-63** `[Greedy | Intermediate | General]` Huffman coding: build the tree and encode a string.
- **INT-64** `[Greedy | Intermediate | General]` Task scheduler with cooldown.
- **INT-65** `[Greedy | Intermediate | General]` Minimum number of platforms / meeting rooms II.
- **INT-66** `[Greedy | Intermediate | General]` Candy distribution; assign cookies.

### Trees
- **INT-67** `[Binary Tree | Intermediate | General]` Lowest common ancestor in a binary tree and in a BST.
- **INT-68** `[Binary Tree | Intermediate | General]` Diameter of a binary tree.
- **INT-69** `[Binary Tree | Intermediate | General]` Serialize and deserialize a binary tree.
- **INT-70** `[Binary Tree | Intermediate | General]` Construct a tree from preorder + inorder; from postorder + inorder.
- **INT-71** `[Binary Tree | Intermediate | General]` Zigzag, vertical, and boundary traversals.
- **INT-72** `[Binary Tree | Intermediate | General]` Maximum path sum in a binary tree.
- **INT-73** `[Binary Tree | Intermediate | General]` Morris traversal (O(1) space inorder).
- **INT-74** `[BST | Intermediate | General]` K-th smallest in a BST; BST iterator.
- **INT-75** `[BST | Intermediate | General]` Convert sorted array/list to a height-balanced BST.
- **INT-76** `[BST | Intermediate | General]` Recover a BST in which two nodes were swapped.
- **INT-77** `[Balanced Trees | Intermediate | General]` Implement AVL rotations (LL, RR, LR, RL).
- **INT-78** `[N-ary Tree | Intermediate | General]` Serialize an N-ary tree; find its diameter.

### Heaps & Priority Queues
- **INT-79** `[Heap | Intermediate | General]` Implement a binary min-heap with heapify, push, pop.
- **INT-80** `[Heap | Intermediate | General]` Merge k sorted lists.
- **INT-81** `[Heap | Intermediate | General]` Find the median from a data stream.
- **INT-82** `[Heap | Intermediate | General]` K closest points to the origin.
- **INT-83** `[Heap | Intermediate | General]` Reorganize string so no two adjacent chars are equal.
- **INT-84** `[Heap | Intermediate | General]` Smallest range covering elements from k lists.
- **INT-85** `[Heap | Intermediate | General]` Heap sort in place; build-heap in O(n) proof.

### Tries
- **INT-86** `[Trie | Intermediate | General]` Implement a trie with insert, search, prefix search.
- **INT-87** `[Trie | Intermediate | General]` Word search II using a trie + backtracking.
- **INT-88** `[Trie | Intermediate | General]` Autocomplete: top-k suggestions per prefix.
- **INT-89** `[Trie | Intermediate | General]` Maximum XOR of two numbers using a binary trie.
- **INT-90** `[Trie | Intermediate | General]` Replace words with their shortest root.

### Dynamic Programming (1D / 2D)
- **INT-91** `[DP | Intermediate | General]` Climbing stairs, house robber I/II, decode ways.
- **INT-92** `[DP | Intermediate | General]` Coin change (min coins and number of ways).
- **INT-93** `[DP | Intermediate | General]` 0/1 knapsack (2D and space-optimized 1D).
- **INT-94** `[DP | Intermediate | General]` Unbounded knapsack; rod cutting.
- **INT-95** `[DP | Intermediate | General]` Longest increasing subsequence in O(n log n).
- **INT-96** `[DP | Intermediate | General]` Longest common subsequence; print the LCS.
- **INT-97** `[DP | Intermediate | General]` Edit distance with reconstruction of operations.
- **INT-98** `[DP | Intermediate | General]` Longest palindromic substring and subsequence.
- **INT-99** `[DP | Intermediate | General]` Partition equal subset sum; target sum.
- **INT-100** `[DP | Intermediate | General]` Unique paths with obstacles; minimum path sum; triangle.
- **INT-101** `[DP | Intermediate | General]` Word break I and II.
- **INT-102** `[DP | Intermediate | General]` Best time to buy and sell stock (all variants: k transactions, cooldown, fee).
- **INT-103** `[DP | Intermediate | General]` Maximal square and maximal rectangle in a binary matrix.
- **INT-104** `[DP | Intermediate | General]` Regular expression and wildcard matching.
- **INT-105** `[DP | Intermediate | General]` Matrix chain multiplication; burst balloons (interval DP).
- **INT-106** `[DP | Intermediate | General]` Distinct subsequences; interleaving string.

### Graphs
- **INT-107** `[Graphs | Intermediate | General]` Number of islands (DFS, BFS, DSU).
- **INT-108** `[Graphs | Intermediate | General]` Clone a graph.
- **INT-109** `[Graphs | Intermediate | General]` Rotting oranges / 01-matrix (multi-source BFS).
- **INT-110** `[Graphs | Intermediate | General]` Word ladder I and II.
- **INT-111** `[Topological Sort | Intermediate | General]` Course schedule I and II (Kahn's and DFS).
- **INT-112** `[Topological Sort | Intermediate | General]` Alien dictionary.
- **INT-113** `[Shortest Path | Intermediate | General]` Dijkstra with a priority queue; explain why negative edges break it.
- **INT-114** `[Shortest Path | Intermediate | General]` Bellman-Ford and detection of negative cycles.
- **INT-115** `[Shortest Path | Intermediate | General]` Floyd-Warshall; cheapest flights within k stops.
- **INT-116** `[Shortest Path | Intermediate | General]` 0-1 BFS with a deque.
- **INT-117** `[Graphs | Intermediate | General]` Bipartite check; detect cycle in a directed graph.
- **INT-118** `[MST | Intermediate | General]` Kruskal (with DSU) and Prim; compare for sparse vs dense graphs.
- **INT-119** `[DSU | Intermediate | General]` Implement union-find with path compression and union by rank.
- **INT-120** `[DSU | Intermediate | General]` Accounts merge; redundant connection; number of provinces.
- **INT-121** `[Graphs | Intermediate | General]` Bridges and articulation points (Tarjan).
- **INT-122** `[Graphs | Intermediate | General]` Strongly connected components (Kosaraju and Tarjan).

### Intervals, Geometry, Misc
- **INT-123** `[Intervals | Intermediate | General]` Insert interval; interval list intersections; employee free time.
- **INT-124** `[Geometry | Intermediate | General]` Check whether a point lies inside a polygon; compute polygon area.
- **INT-125** `[Geometry | Intermediate | General]` Convex hull (Graham scan / Andrew's monotone chain).
- **INT-126** `[Design | Intermediate | General]` LRU and LFU cache with O(1) operations.
- **INT-127** `[Design | Intermediate | General]` Time-based key-value store with binary search on timestamps.
- **INT-128** `[Design | Intermediate | General]` Design a randomized set with O(1) insert, delete, getRandom.
- **INT-129** `[Design | Intermediate | General]` Design a hit counter and a rate limiter (sliding log, sliding counter).

### Intermediate Domain Problems
- **INT-130** `[Trie | Intermediate | Web]` Implement HTTP route matching with static, `:param`, and `*wildcard` segments using a trie.
- **INT-131** `[Hash Tables | Intermediate | Web]` Implement a cache with TTL expiry using a hash map and a min-heap.
- **INT-132** `[Heap | Intermediate | Web]` Design a job scheduler for delayed tasks (run at timestamp T) with cancel support.
- **INT-133** `[Graphs | Intermediate | Web]` Detect circular dependencies in a JS module import graph and print the cycle.
- **INT-134** `[Trees | Intermediate | Web]` Diff two DOM-like trees and output minimal insert/remove/move operations (simplified virtual DOM).
- **INT-135** `[Stack | Intermediate | Web]` Validate and minify nested HTML tags using a stack, including self-closing tags.
- **INT-136** `[Strings | Intermediate | Web]` Implement URL normalization (resolve `.` and `..`, percent-decoding, default ports).
- **INT-137** `[Hash Tables | Intermediate | Security]` Detect duplicate or reused password hashes across a large user table while preserving privacy (hash-then-bucket).
- **INT-138** `[Strings | Intermediate | Security]` Detect SQL-injection-like patterns by tokenizing input with a finite state machine.
- **INT-139** `[Sliding Window | Intermediate | Security]` Detect brute-force login attempts: more than N failures within W seconds per IP.
- **INT-140** `[Trie | Intermediate | Security]` Match IP addresses against a blocklist of CIDR ranges using a binary trie.
- **INT-141** `[Hash Tables | Intermediate | Security]` Implement a rainbow-table-like chain lookup and explain why salting defeats it.
- **INT-142** `[Bit Manipulation | Intermediate | Security]` Implement CRC32 bitwise and table-driven; compare speed.
- **INT-143** `[Arrays | Intermediate | DataSci]` Implement rolling mean and variance in a single pass (Welford's algorithm).
- **INT-144** `[Sorting | Intermediate | DataSci]` Compute percentiles and quantiles; discuss interpolation methods.
- **INT-145** `[Hash Tables | Intermediate | DataSci]` Implement one-hot encoding and label encoding with an unseen-category fallback.
- **INT-146** `[Heap | Intermediate | DataSci]` Implement k-nearest neighbors using a bounded max-heap.
- **INT-147** `[Matrix | Intermediate | DataSci]` Implement matrix multiplication and discuss cache-friendly loop ordering.
- **INT-148** `[Sorting | Intermediate | DataSci]` Perform a sort-merge join and a hash join of two tables; compare complexity.
- **INT-149** `[Prefix Sum | Intermediate | DataSci]` Implement a cumulative distribution function from a histogram, then sample from it with binary search.
- **INT-150** `[Queue | Intermediate | Embedded]` Implement a priority-based task scheduler with static memory only.
- **INT-151** `[Bit Manipulation | Intermediate | Embedded]` Implement a bitmap allocator for fixed-size memory blocks (find-first-zero with `ctz`).
- **INT-152** `[Arrays | Intermediate | Embedded]` Implement a debouncing algorithm for button input using a shift-register history.
- **INT-153** `[Arrays | Intermediate | Embedded]` Implement a median filter of window 5 for noisy ADC data without dynamic allocation.
- **INT-154** `[Bit Manipulation | Intermediate | Embedded]` Implement CRC-16 (CCITT) and verify framed packets from a serial stream.
- **INT-155** `[Strings | Intermediate | Embedded]` Parse AT-command responses from a modem in a streaming, byte-at-a-time state machine.
- **INT-156** `[Linked List | Intermediate | Embedded]` Implement a memory pool with an intrusive free list; discuss fragmentation.

---

## 3. Advanced (Core Topics)

### Advanced Data Structures
- **ADV-1** `[Segment Tree | Advanced | General]` Build a segment tree for range sum/min/max with point updates.
- **ADV-2** `[Segment Tree | Advanced | General]` Implement lazy propagation for range add + range sum.
- **ADV-3** `[Segment Tree | Advanced | General]` Count smaller numbers after self using a segment tree or BIT.
- **ADV-4** `[Segment Tree | Advanced | General]` Persistent segment tree: k-th smallest in a range, supporting versions.
- **ADV-5** `[Segment Tree | Advanced | General]` Segment tree beats / merge sort tree for range queries with order statistics.
- **ADV-6** `[Fenwick Tree | Advanced | General]` Implement a BIT with range update and range query.
- **ADV-7** `[Fenwick Tree | Advanced | General]` 2D Fenwick tree for rectangle sums with updates.
- **ADV-8** `[Sparse Table | Advanced | General]` Range minimum query in O(1) with O(n log n) preprocessing.
- **ADV-9** `[Sqrt Decomposition | Advanced | General]` Answer range queries with updates using sqrt decomposition; implement Mo's algorithm for offline queries.
- **ADV-10** `[Balanced Trees | Advanced | General]` Implement a red-black tree insertion and explain the recoloring cases.
- **ADV-11** `[Balanced Trees | Advanced | General]` Implement a treap and a splay tree; compare amortized bounds.
- **ADV-12** `[Balanced Trees | Advanced | General]` Order-statistic tree: rank and select in O(log n).
- **ADV-13** `[B-Tree | Advanced | General]` Implement a B-tree / B+ tree insertion and explain disk-block alignment.
- **ADV-14** `[Skip List | Advanced | General]` Implement a skip list; analyze expected search cost.
- **ADV-15** `[Heap | Advanced | General]` Implement a Fibonacci heap's decrease-key and amortized analysis; pairing heap alternative.
- **ADV-16** `[Heap | Advanced | General]` Implement a double-ended priority queue (min-max heap or two heaps with lazy deletion).
- **ADV-17** `[Trie | Advanced | General]` Compressed (radix/Patricia) trie; suffix automaton for substring queries.
- **ADV-18** `[Trie | Advanced | General]` Aho-Corasick for multi-pattern search with failure links.
- **ADV-19** `[DSU | Advanced | General]` Offline dynamic connectivity with rollback DSU and divide and conquer on time.
- **ADV-20** `[DSU | Advanced | General]` Weighted DSU (potentials) to handle equation constraints like `a/b = 2.0`.
- **ADV-21** `[Tree Algorithms | Advanced | General]` Binary lifting for LCA and k-th ancestor.
- **ADV-22** `[Tree Algorithms | Advanced | General]` Euler tour + segment tree for subtree queries.
- **ADV-23** `[Tree Algorithms | Advanced | General]` Heavy-light decomposition for path queries.
- **ADV-24** `[Tree Algorithms | Advanced | General]` Centroid decomposition: count paths of length k.
- **ADV-25** `[Tree Algorithms | Advanced | General]` Rerooting DP: sum of distances to all nodes.
- **ADV-26** `[Tree Algorithms | Advanced | General]` Tree isomorphism via canonical hashing.
- **ADV-27** `[Interval Trees | Advanced | General]` Implement an interval tree for stabbing queries; sweep-line alternative.
- **ADV-28** `[Spatial Structures | Advanced | General]` Implement a k-d tree for nearest neighbor and range search.
- **ADV-29** `[Spatial Structures | Advanced | General]` Quadtree / R-tree for 2D range queries; analyze degeneracy.
- **ADV-30** `[Link-Cut Trees | Expert | General]` Implement link-cut trees for dynamic forests (link, cut, path aggregate).
- **ADV-31** `[Rope | Advanced | General]` Implement a rope for efficient text insertion and deletion in large documents.
- **ADV-32** `[Van Emde Boas | Expert | General]` Explain and sketch a van Emde Boas tree and its O(log log U) operations.

### Advanced Graph Algorithms
- **ADV-33** `[Shortest Path | Advanced | General]` A* search with admissible and consistent heuristics; prove optimality.
- **ADV-34** `[Shortest Path | Advanced | General]` Johnson's algorithm for all-pairs shortest paths in sparse graphs.
- **ADV-35** `[Shortest Path | Advanced | General]` Dijkstra with k-th shortest path / second-shortest path.
- **ADV-36** `[Shortest Path | Advanced | General]` Shortest path with state (keys and doors, at most k removals).
- **ADV-37** `[Network Flow | Advanced | General]` Implement Ford-Fulkerson, Edmonds-Karp, and Dinic's algorithm.
- **ADV-38** `[Network Flow | Advanced | General]` Max-flow min-cut: find the minimum cut set and explain duality.
- **ADV-39** `[Network Flow | Advanced | General]` Bipartite matching via flow; Hopcroft-Karp.
- **ADV-40** `[Network Flow | Advanced | General]` Min-cost max-flow for assignment problems.
- **ADV-41** `[Matching | Expert | General]` Hungarian algorithm for the assignment problem.
- **ADV-42** `[Graphs | Advanced | General]` 2-SAT using SCC.
- **ADV-43** `[Graphs | Advanced | General]` Eulerian path/circuit (Hierholzer); reconstruct itinerary.
- **ADV-44** `[Graphs | Advanced | General]` Hamiltonian path with bitmask DP; Travelling Salesman in O(2ⁿ·n²).
- **ADV-45** `[MST | Advanced | General]` Second-best MST; MST with edge-weight updates.
- **ADV-46** `[MST | Advanced | General]` Minimum spanning arborescence (Chu-Liu/Edmonds).
- **ADV-47** `[Graphs | Advanced | General]` Bi-connected components and block-cut tree.
- **ADV-48** `[Graphs | Advanced | General]` Condensation DAG + DP to count reachable pairs.
- **ADV-49** `[Graphs | Advanced | General]` Graph coloring and chromatic number heuristics; why it is NP-hard.
- **ADV-50** `[Graphs | Advanced | General]` Dominator tree computation.
- **ADV-51** `[Graphs | Advanced | General]` Tarjan's offline LCA.

### Advanced Dynamic Programming
- **ADV-52** `[DP | Advanced | General]` Bitmask DP: assign tasks to people, shortest superstring, partition into k subsets.
- **ADV-53** `[DP | Advanced | General]` Digit DP: count numbers ≤ N with digit-sum or digit-constraint properties.
- **ADV-54** `[DP | Advanced | General]` DP on trees: maximum independent set, tree diameter, tree knapsack.
- **ADV-55** `[DP | Advanced | General]` DP on DAGs and on graphs with SCC condensation.
- **ADV-56** `[DP | Advanced | General]` Knuth optimization and divide-and-conquer optimization for DP.
- **ADV-57** `[DP | Advanced | General]` Convex hull trick / Li Chao tree for DP of the form `dp[i] = min(dp[j] + b[j]·a[i])`.
- **ADV-58** `[DP | Advanced | General]` Profile (broken-profile) DP: domino tilings of an m×n grid.
- **ADV-59** `[DP | Advanced | General]` Probability / expected value DP (dice, random walks, coupon collector).
- **ADV-60** `[DP | Advanced | General]` Matrix exponentiation to compute linear recurrences in O(k³ log n).
- **ADV-61** `[DP | Advanced | General]` SOS DP (sum over subsets).
- **ADV-62** `[DP | Advanced | General]` Interval DP: optimal BST, palindrome partitioning II, strange printer.
- **ADV-63** `[DP | Advanced | General]` DP with monotonic deque optimization (sliding window DP).
- **ADV-64** `[DP | Advanced | General]` Longest path in DAG with constraints; counting paths modulo prime.
- **ADV-65** `[DP | Advanced | General]` Egg drop problem in O(k log n) and with binary search on moves.

### Advanced Strings
- **ADV-66** `[String Algorithms | Advanced | General]` KMP and Z-algorithm: implement and compare.
- **ADV-67** `[String Algorithms | Advanced | General]` Rabin-Karp with rolling hash; double hashing to avoid collisions.
- **ADV-68** `[String Algorithms | Advanced | General]` Manacher's algorithm for longest palindromic substring in O(n).
- **ADV-69** `[String Algorithms | Advanced | General]` Suffix array with LCP array; count distinct substrings.
- **ADV-70** `[String Algorithms | Advanced | General]` Suffix automaton: count occurrences, longest repeated substring.
- **ADV-71** `[String Algorithms | Advanced | General]` Burrows-Wheeler Transform and its inverse.
- **ADV-72** `[String Algorithms | Advanced | General]` Lyndon factorization and minimal rotation (Booth's algorithm).
- **ADV-73** `[String Algorithms | Advanced | General]` Shortest palindrome by prepending; longest happy prefix.
- **ADV-74** `[String Algorithms | Advanced | General]` Implement LZ77/LZ78 compression and decompression.
- **ADV-75** `[String Algorithms | Advanced | General]` Implement a regex engine via NFA → DFA construction (Thompson's).

### Advanced Math & Number Theory
- **ADV-76** `[Number Theory | Advanced | General]` Modular inverse via extended Euclid and Fermat; compute nCr mod p with precomputed factorials.
- **ADV-77** `[Number Theory | Advanced | General]` Chinese Remainder Theorem for non-coprime moduli.
- **ADV-78** `[Number Theory | Advanced | General]` Miller-Rabin primality test; Pollard's rho factorization.
- **ADV-79** `[Number Theory | Advanced | General]` Segmented sieve; linear sieve with smallest prime factor.
- **ADV-80** `[Number Theory | Advanced | General]` Euler's totient and Möbius function computation up to n.
- **ADV-81** `[Combinatorics | Advanced | General]` Catalan numbers, Stirling numbers, derangements, inclusion-exclusion.
- **ADV-82** `[Number Theory | Advanced | General]` Fast Fourier Transform / NTT for polynomial multiplication; big-integer multiplication.
- **ADV-83** `[Linear Algebra | Advanced | General]` Gaussian elimination mod p; solve XOR basis problems (linear basis).
- **ADV-84** `[Game Theory | Advanced | General]` Nim, Sprague-Grundy theorem, and game DP on states.
- **ADV-85** `[Math | Advanced | General]` Implement arbitrary-precision integer addition, multiplication (Karatsuba), and division.

### Advanced Techniques
- **ADV-86** `[Divide and Conquer | Advanced | General]` Closest pair of points in O(n log n).
- **ADV-87** `[Divide and Conquer | Advanced | General]` CDQ divide and conquer for 3D dominance queries.
- **ADV-88** `[Randomized Algorithms | Advanced | General]` Reservoir sampling, weighted reservoir sampling, Fisher-Yates shuffle proof.
- **ADV-89** `[Randomized Algorithms | Advanced | General]` Karger's min-cut; analyze success probability.
- **ADV-90** `[Probabilistic Structures | Advanced | General]` Bloom filter: derive optimal k and m for target false-positive rate.
- **ADV-91** `[Probabilistic Structures | Advanced | General]` Counting Bloom filter and cuckoo filter (support deletion).
- **ADV-92** `[Probabilistic Structures | Advanced | General]` Count-Min Sketch for heavy hitters; error bounds.
- **ADV-93** `[Probabilistic Structures | Advanced | General]` HyperLogLog: implement cardinality estimation with bias correction.
- **ADV-94** `[Probabilistic Structures | Advanced | General]` MinHash and Locality-Sensitive Hashing for near-duplicate detection.
- **ADV-95** `[Hashing | Advanced | General]` Cuckoo hashing, hopscotch hashing, Robin Hood hashing: compare probe behaviour.
- **ADV-96** `[Hashing | Advanced | General]` Perfect hashing (FKS) for a static key set.
- **ADV-97** `[Hashing | Advanced | General]` Consistent hashing with virtual nodes; rendezvous hashing.
- **ADV-98** `[Amortized Analysis | Advanced | General]` Prove amortized bounds for union-find (inverse Ackermann intuition) and splay trees.
- **ADV-99** `[Approximation | Advanced | General]` 2-approximation for vertex cover; greedy set cover ln n bound.
- **ADV-100** `[NP-Completeness | Advanced | General]` Reduce 3-SAT to Clique or Subset-Sum; explain pseudo-polynomial time.
- **ADV-101** `[Backtracking | Advanced | General]` Branch and bound for TSP / knapsack; meet in the middle for subset sum.
- **ADV-102** `[Online Algorithms | Advanced | General]` Competitive ratio of LRU vs. optimal offline (Belady) paging.
- **ADV-103** `[Streaming | Advanced | General]` Misra-Gries and Space-Saving for frequent items; sliding-window distinct count.
- **ADV-104** `[External Memory | Advanced | General]` External merge sort and the I/O model; choose k-way fan-in.
- **ADV-105** `[Cache Efficiency | Advanced | General]` Cache-oblivious matrix transpose; van Emde Boas layout.
- **ADV-106** `[Concurrency | Advanced | General]` Lock-free stack (Treiber) and the ABA problem; Michael-Scott queue.
- **ADV-107** `[Concurrency | Advanced | General]` Concurrent hash map with striped locking vs. lock-free; read-copy-update.
- **ADV-108** `[Persistent Structures | Advanced | General]` Persistent stack, queue, and array via path copying.
- **ADV-109** `[Compression | Advanced | General]` Arithmetic coding / ANS vs. Huffman: compression efficiency trade-offs.
- **ADV-110** `[Computational Geometry | Advanced | General]` Sweep line: segment intersection (Bentley-Ottmann), skyline problem.
- **ADV-111** `[Computational Geometry | Advanced | General]` Rotating calipers for polygon diameter; half-plane intersection.
- **ADV-112** `[Computational Geometry | Advanced | General]` Delaunay triangulation / Voronoi diagram: explain incremental construction.
- **ADV-113** `[Offline Queries | Advanced | General]` Offline processing with sorting + BIT (e.g., count distinct in range).
- **ADV-114** `[Matrix | Advanced | General]` Largest rectangle of 1s; submatrix sum ≤ k with prefix sums + ordered set.
- **ADV-115** `[Design | Advanced | General]` Design an in-memory SQL-like table with indexes (hash and B-tree) and range scans.
- **ADV-116** `[Design | Advanced | General]` Design a text editor with undo/redo using gap buffer or piece table.
- **ADV-117** `[Design | Advanced | General]` Design a file system with path trie, hard links, and longest-prefix lookup.
- **ADV-118** `[Design | Advanced | General]` Design an order book matching engine with price-time priority.

---

## 4. Advanced: Web Development

> Focus: request handling, caching, routing, real-time systems, search, rendering, scale.

- **WEB-1** `[Trie | Advanced | Web]` Build a high-performance router supporting static routes, params, regex constraints, and wildcards; benchmark against a linear scan. Handle route priority conflicts.
- **WEB-2** `[Hash Tables + Linked List | Advanced | Web]` Implement an LRU cache with O(1) ops, then extend to LFU, then to a TTL-aware cache with lazy plus periodic eviction.
- **WEB-3** `[Probabilistic Structures | Advanced | Web]` Use a Bloom filter in front of a database to avoid lookups for non-existent usernames. Quantify memory and false-positive trade-offs for 100M users.
- **WEB-4** `[Sliding Window | Advanced | Web]` Implement token bucket, leaky bucket, fixed window, sliding log, and sliding window counter rate limiters. Compare memory, accuracy, and burst behaviour.
- **WEB-5** `[Hashing | Advanced | Web]` Implement consistent hashing for a distributed cache cluster with virtual nodes. Handle node addition and removal with minimal key movement. Measure load imbalance.
- **WEB-6** `[Trees | Advanced | Web]` Implement a virtual DOM diffing algorithm with keyed children using LIS to minimize moves. Explain why keys matter.
- **WEB-7** `[DP | Advanced | Web]` Implement Myers' diff algorithm for text diffs (as used in Git and code review tools). Analyze O(ND).
- **WEB-8** `[Graphs | Advanced | Web]` Build a dependency resolver for package management (npm-like) with semver ranges. Detect conflicts and cycles; explain why this is NP-hard in general (SAT reduction).
- **WEB-9** `[Graphs | Advanced | Web]` Implement incremental build ordering with topological sort and change propagation (like a bundler). Re-build only the affected subgraph.
- **WEB-10** `[Trie + Heap | Advanced | Web]` Design typeahead search suggestions: weighted top-k per prefix, with live frequency updates. Compare trie-with-cached-topk against inverted index approaches.
- **WEB-11** `[Inverted Index | Advanced | Web]` Implement an inverted index with TF-IDF / BM25 scoring, phrase queries via positional postings, and posting-list intersection using skip pointers.
- **WEB-12** `[Heap | Advanced | Web]` Merge ranked results from N sharded search nodes using a k-way merge; handle partial failures and deduplication.
- **WEB-13** `[Hashing | Advanced | Web]` Implement a URL shortener supporting custom aliases, expiry, analytics counters, and a distributed ID generator (Snowflake-style). Discuss base62 encoding and collision strategies.
- **WEB-14** `[Heap + Hash | Advanced | Web]` Design a real-time leaderboard supporting rank queries, top-k, and score updates for 100M players. Compare skip list (Redis ZSET), order-statistic tree, and bucketed approaches.
- **WEB-15** `[CRDT | Expert | Web]` Implement a CRDT (LWW-Register, G-Counter, PN-Counter, OR-Set) and a sequence CRDT (RGA/Logoot) for collaborative text editing. Prove convergence.
- **WEB-16** `[Operational Transform | Expert | Web]` Implement operational transformation for two concurrent text edits. Show how the transform function preserves intention.
- **WEB-17** `[Rope / Piece Table | Advanced | Web]` Build a document model for an in-browser editor supporting 100MB files with fast insert/delete and cursor mapping.
- **WEB-18** `[Queue | Advanced | Web]` Design a reliable job queue with retries, exponential backoff with jitter, dead-letter queue, visibility timeout, and idempotency keys.
- **WEB-19** `[Heap | Advanced | Web]` Implement a timer wheel (hierarchical) for millions of timeouts (WebSocket idle timeouts); compare with a min-heap.
- **WEB-20** `[Graphs | Advanced | Web]` Build a social graph service: friend suggestions via mutual friends (BFS depth 2 with pruning), and "degrees of separation" using bidirectional BFS.
- **WEB-21** `[Graphs | Advanced | Web]` Implement PageRank with power iteration, handle dangling nodes and spider traps, and distribute computation across partitions.
- **WEB-22** `[Heap + Hash | Advanced | Web]` Compute trending topics over a sliding time window using Count-Min Sketch + min-heap, with decay.
- **WEB-23** `[Sorting + Merge | Advanced | Web]` Implement cursor-based pagination over a feed merged from many sources, stable under inserts and deletes.
- **WEB-24** `[Merkle Tree | Advanced | Web]` Use Merkle trees to sync two replicas of a dataset efficiently; find the differing key ranges in O(d log n).
- **WEB-25** `[Hash Tables | Advanced | Web]` Implement a content-addressable store with deduplication via chunking (rolling hash / Rabin fingerprint, content-defined chunking).
- **WEB-26** `[Interval Tree | Advanced | Web]` Build a booking/calendar system that detects conflicts and finds free slots across many resources and time zones.
- **WEB-27** `[Heap | Advanced | Web]` Implement a priority-aware load balancer (least connections, weighted round robin, power-of-two-choices); simulate and compare tail latency.
- **WEB-28** `[Graphs | Advanced | Web]` Implement a CDN request-routing algorithm minimizing latency under capacity constraints (min-cost flow formulation).
- **WEB-29** `[Tries | Advanced | Web]` Implement a CSS selector matching engine: right-to-left matching with Bloom filter ancestor hints.
- **WEB-30** `[Stack + Parsing | Advanced | Web]` Write a JSON parser, and then a streaming (SAX-like) parser with bounded memory; handle deeply nested input without stack overflow.
- **WEB-31** `[Parsing | Advanced | Web]` Implement a Pratt parser for a template-expression language; evaluate with a safe sandbox (no arbitrary code).
- **WEB-32** `[Trees | Advanced | Web]` Implement a markdown-to-HTML converter using a block + inline two-pass AST; discuss pathological inputs causing O(n²).
- **WEB-33** `[Compression | Advanced | Web]` Implement DEFLATE-style compression (LZ77 + Huffman) and compare to Brotli's static dictionary idea for web assets.
- **WEB-34** `[Graphs | Advanced | Web]` Build a GraphQL query planner: resolve dependency order of fields across microservices, batch requests (DataLoader), and avoid N+1 queries.
- **WEB-35** `[Caching | Advanced | Web]` Design cache invalidation for a tag-based CDN (surrogate keys): efficient purge of all pages tagged with `product:42`.
- **WEB-36** `[Hash Tables | Advanced | Web]` Implement HTTP/2 HPACK header compression: static + dynamic table with eviction.
- **WEB-37** `[Hashing | Advanced | Web]` Implement session storage with sharded Redis-like nodes, sticky sessions via consistent hashing, and graceful failover.
- **WEB-38** `[Segment Tree | Advanced | Web]` Real-time analytics: maintain per-minute counters and answer "requests in the last X minutes" for arbitrary X using a segment tree / BIT / ring of buckets.
- **WEB-39** `[DP | Advanced | Web]` Optimize bundle splitting: given module dependency sizes and routes, choose chunks to minimize total download per route (NP-hard; discuss heuristics).
- **WEB-40** `[Graphs | Advanced | Web]` Detect and break deadlocks in a distributed lock manager using a wait-for graph and cycle detection with victim selection.
- **WEB-41** `[Event Systems | Advanced | Web]` Implement an event emitter with priority, once-handlers, wildcard topics (trie), and safe removal during dispatch.
- **WEB-42** `[Priority Queue | Advanced | Web]` Implement a React-style scheduler: cooperative time-slicing with priority lanes and starvation prevention.
- **WEB-43** `[Concurrency | Advanced | Web]` Implement a promise pool (bounded concurrency) with cancellation and ordered result collection, in O(1) per scheduling decision.
- **WEB-44** `[Geohash / Spatial | Advanced | Web]` Implement geohash and quadtree for "restaurants near me"; handle boundary cases at cell edges and poles.
- **WEB-45** `[Hash Tables | Advanced | Web]` Design a feature-flag / A-B testing allocator: deterministic bucketing by user ID hash, sticky across sessions, with mutually exclusive experiments.
- **WEB-46** `[Graphs | Expert | Web]` Implement a recommendation engine using item-item collaborative filtering with sparse matrices and top-k neighbor retrieval via LSH.
- **WEB-47** `[Sliding Window | Advanced | Web]` Detect anomalous traffic spikes (DDoS-like) per endpoint using an exponentially weighted moving average and a count-min sketch for per-IP counts.
- **WEB-48** `[LSM / B-Tree | Expert | Web]` Implement a simplified LSM tree (memtable, SSTables, compaction, bloom filters). Compare write amplification against a B-tree.
- **WEB-49** `[Hash Tables | Advanced | Web]` Implement a distributed unique-visitor counter using HyperLogLog with mergeable sketches across edge nodes.
- **WEB-50** `[Sorting | Advanced | Web]` Implement stable multi-key sorting for a data grid (client-side) with virtualization and incremental re-sort on cell edits.

---

## 5. Advanced: Cybersecurity

> Focus: cryptographic primitives, detection, forensics, network defense, malware analysis-adjacent structures. Questions are defensive or educational.

- **SEC-1** `[Hashing | Advanced | Security]` Implement SHA-256 from the spec (message schedule, compression function). Verify against test vectors and explain Merkle-Damgård and length-extension attacks.
- **SEC-2** `[Hashing | Advanced | Security]` Implement HMAC and PBKDF2; explain why iteration counts matter. Compare to bcrypt, scrypt (memory-hard), and Argon2 in terms of data-structure access patterns.
- **SEC-3** `[Birthday Paradox | Advanced | Security]` Derive the expected number of hashes before a collision for an n-bit hash. Write a simulation using a hash table, then using Floyd's cycle-finding for memory-free collision search (Pollard's rho style).
- **SEC-4** `[Time-Memory Tradeoff | Advanced | Security]` Implement Hellman tables / rainbow tables for a toy hash function (16–24 bits). Analyze success probability, chain merges, and why salting breaks precomputation.
- **SEC-5** `[Number Theory | Advanced | Security]` Implement RSA from scratch: key generation with Miller-Rabin, modular exponentiation, CRT optimization, and padding (OAEP). Explain why textbook RSA is insecure.
- **SEC-6** `[Number Theory | Advanced | Security]` Implement Diffie-Hellman and elliptic-curve point addition and scalar multiplication (double-and-add). Then implement a constant-time Montgomery ladder.
- **SEC-7** `[Number Theory | Expert | Security]` Implement Pollard's rho and baby-step giant-step for discrete logarithm on small groups; analyze O(√n) time and space trade-offs.
- **SEC-8** `[Bit Manipulation | Advanced | Security]` Implement AES (S-box generation via GF(2⁸) inverse, ShiftRows, MixColumns, key schedule). Explain why table lookups leak via cache timing and how bitslicing mitigates it.
- **SEC-9** `[Bit Manipulation | Advanced | Security]` Implement ChaCha20 and Poly1305; explain why ARX designs are constant-time friendly.
- **SEC-10** `[Side Channels | Expert | Security]` Write a constant-time comparison function and a constant-time conditional select. Explain how naive `memcmp` or early-exit loops leak via timing; why compilers may undo your protections.
- **SEC-11** `[Merkle Tree | Advanced | Security]` Implement a Merkle tree with inclusion and consistency proofs (Certificate Transparency style). Prove a proof size of O(log n).
- **SEC-12** `[Hash Chain | Advanced | Security]` Implement a tamper-evident append-only log with hash chaining; then extend with signed checkpoints and discuss rollback attacks.
- **SEC-13** `[Hash Chain | Advanced | Security]` Implement S/KEY one-time passwords and Lamport signatures using hash chains; analyze one-time use constraints.
- **SEC-14** `[Secret Sharing | Advanced | Security]` Implement Shamir's secret sharing over GF(p) using polynomial interpolation; support k-of-n reconstruction.
- **SEC-15** `[Probabilistic Structures | Advanced | Security]` Build a Bloom-filter-based malicious URL pre-filter with a verification fallback. Evaluate false positives, and explain the privacy leakage of Safe-Browsing-style hash-prefix lookups.
- **SEC-16** `[Trie | Advanced | Security]` Implement longest-prefix match for IPv4/IPv6 firewall rules using a compressed binary trie (Patricia). Support rule priorities and overlapping CIDRs.
- **SEC-17** `[Aho-Corasick | Advanced | Security]` Build a multi-pattern signature scanner (IDS-style, like Snort) with Aho-Corasick; handle case-insensitivity, overlapping matches, and streaming across packet boundaries.
- **SEC-18** `[String Algorithms | Advanced | Security]` Implement a rolling-hash based fuzzy-hash (ssdeep-like context-triggered piecewise hashing) and compute similarity between two binaries.
- **SEC-19** `[Automata | Advanced | Security]` Compile regex signatures to a DFA with minimization, then analyze ReDoS: construct a pattern causing exponential backtracking and show how a DFA/NFA-simulation engine avoids it.
- **SEC-20** `[Parsing | Advanced | Security]` Implement a tokenizer-based SQL-injection detector and compare to naive blacklist; show evasion cases (comments, encodings) and why parameterized queries are the real fix.
- **SEC-21** `[Graphs | Advanced | Security]` Model attack graphs: nodes as host states, edges as exploits. Compute the minimal-cost attack path (Dijkstra) and minimal set of fixes (minimum cut / set cover).
- **SEC-22** `[Graphs | Advanced | Security]` Detect lateral movement in authentication logs by building a temporal graph and finding unusual paths via BFS with time constraints.
- **SEC-23** `[Graphs | Advanced | Security]` Build a botnet / community detector using connected components and label propagation on a network-flow graph.
- **SEC-24** `[Graphs | Advanced | Security]` Dominator-tree analysis of a control-flow graph to find unreachable or privilege-escalation paths in a binary (defensive static analysis).
- **SEC-25** `[Sliding Window | Advanced | Security]` Detect port scans and credential stuffing: per-source distinct-destination counting with sliding windows and HyperLogLog for scale.
- **SEC-26** `[Count-Min Sketch | Advanced | Security]` Find heavy hitters (top talkers) in NetFlow at line rate with bounded memory; evaluate error vs. width/depth parameters.
- **SEC-27** `[Entropy | Advanced | Security]` Compute Shannon entropy over sliding windows of a file/packet payload to flag packed or encrypted malware and DGA domains.
- **SEC-28** `[DP | Advanced | Security]` Detect DGA (domain generation algorithm) domains using n-gram frequency tables and Markov-chain scoring; discuss data-structure choices for fast lookup.
- **SEC-29** `[Strings | Advanced | Security]` Implement the Levenshtein automaton / BK-tree for typosquatting domain detection at scale.
- **SEC-30** `[Hash Tables | Advanced | Security]` Design a password breach checker using k-anonymity (hash prefix buckets). Analyze privacy leakage and bucket-size distribution.
- **SEC-31** `[Hash Tables | Advanced | Security]` Hash-flooding DoS: explain how adversarial keys degrade hash tables to O(n); implement SipHash and randomized seeding; compare with tree-ified buckets.
- **SEC-32** `[Sorting | Advanced | Security]` Quicksort worst-case adversarial inputs (algorithmic complexity attacks). Implement introsort and explain why it resists this.
- **SEC-33** `[Memory Safety | Advanced | Security]` Implement a bounds-checked buffer abstraction and a safe string builder in C. Show how off-by-one errors lead to overflows and how canaries/ASLR mitigate exploitation.
- **SEC-34** `[Allocators | Expert | Security]` Implement a hardened heap allocator with guard pages, randomized allocation, and quarantine for freed chunks to detect use-after-free and double-free.
- **SEC-35** `[Stack | Advanced | Security]` Implement a shadow stack and explain how it mitigates return-oriented programming; model gadget chains as a graph-search problem (defensive analysis).
- **SEC-36** `[Bit Manipulation | Advanced | Security]` Implement a linear feedback shift register (LFSR) and break it with Berlekamp-Massey; explain why LFSRs alone are not secure.
- **SEC-37** `[Randomness | Advanced | Security]` Implement a CSPRNG (e.g., HMAC-DRBG), and show how a predictable PRNG (Mersenne Twister state recovery from 624 outputs) breaks session tokens.
- **SEC-38** `[Bloom Filter | Advanced | Security]` Implement a counting Bloom filter for revocation lists (certificates) and compare to CRLite-style cascading filters.
- **SEC-39** `[Tries | Advanced | Security]` Build an efficient password-policy checker against a dictionary of 10M breached passwords using a compressed trie / FST, with leetspeak normalization.
- **SEC-40** `[Access Control | Advanced | Security]` Implement role hierarchies (RBAC) with permission inheritance; answer "can user U do action A on resource R?" in O(1) after preprocessing using DAG closure and bitsets.
- **SEC-41** `[Graphs | Advanced | Security]` Implement ABAC / policy evaluation with a decision tree compiled from rules; detect conflicting and shadowed rules.
- **SEC-42** `[Interval Tree | Advanced | Security]` Implement a firewall rule-conflict analyzer on port ranges and IP ranges using interval trees / multi-dimensional range structures.
- **SEC-43** `[Zero Knowledge / Commitments | Expert | Security]` Implement a hash commitment scheme and a Merkle-based set-membership proof; discuss binding and hiding properties.
- **SEC-44** `[Bloom / Hashing | Advanced | Security]` Implement a secure deduplication scheme with convergent encryption; discuss confirmation-of-file attacks.
- **SEC-45** `[Graphs | Expert | Security]` Taint analysis: propagate taint labels across a program dependence graph using worklist dataflow; detect source→sink flows.
- **SEC-46** `[Sets / Bitsets | Advanced | Security]` Implement dataflow analysis with bitsets (reaching definitions) for a vulnerability scanner.
- **SEC-47** `[Fuzzing | Advanced | Security]` Implement a coverage-guided fuzzer's core: edge coverage bitmap, corpus scheduling with a priority queue, and input mutation strategies.
- **SEC-48** `[Strings | Advanced | Security]` Implement a canonicalization routine for file paths and URLs that is safe against traversal (`../`, double encoding, Unicode normalization, symlinks).
- **SEC-49** `[Hash Tables | Advanced | Security]` Implement an anti-replay window (IPsec-style sliding bitmap) for sequence numbers; handle out-of-order packets in O(1).
- **SEC-50** `[Compression | Advanced | Security]` Explain CRIME/BREACH: how compression before encryption leaks plaintext via length. Simulate the attack's guessing loop on a toy LZ-compressed oracle (educational, local simulation only).
- **SEC-51** `[Hash Tables | Advanced | Security]` Implement a Cuckoo filter-based allowlist/blocklist for network appliances and analyze insertion failure behaviour near load factor 95%.
- **SEC-52** `[Graphs | Advanced | Security]` Detect cycles and privilege escalation in sudoers-like delegation graphs and Kerberos-delegation-like trust graphs (BloodHound-style shortest path analysis from defender perspective).
- **SEC-53** `[Heap | Advanced | Security]` Build a SIEM correlation engine core: event stream, time-window rules, and prioritized alert queue with deduplication and suppression.
- **SEC-54** `[Suffix Structures | Advanced | Security]` Find common code substrings across malware samples using suffix automaton / suffix array for family clustering.
- **SEC-55** `[Locality-Sensitive Hashing | Advanced | Security]` Cluster similar malware binaries using MinHash on opcode n-grams and LSH banding; tune bands/rows for target similarity threshold.
- **SEC-56** `[Error Correction | Advanced | Security]` Implement Reed-Solomon or Hamming codes; discuss use in secure QR codes and storage integrity.
- **SEC-57** `[Rate Limiting | Advanced | Security]` Design an account-lockout / adaptive-throttle system resistant to both brute force and lockout-DoS using per-account and per-IP counters with decay.
- **SEC-58** `[Hash Tables | Advanced | Security]` Implement a Merkle Patricia trie (Ethereum style) and prove inclusion of a key-value pair.
- **SEC-59** `[Number Theory | Expert | Security]` Implement the Pohlig-Hellman idea and explain why safe primes/prime-order groups matter.
- **SEC-60** `[Graphs | Expert | Security]` Implement a simplified onion routing path selection that avoids correlated relays (same /16, same operator) using graph constraints.

---

## 6. Advanced: Data Science

> Focus: scalable statistics, indexing for ML, sampling, streaming, sparse data, optimization, and performance.

- **DS-1** `[Streaming Stats | Advanced | DataSci]` Implement Welford's online algorithm for mean/variance and extend to covariance and parallel merging (Chan's formula). Explain numerical stability.
- **DS-2** `[Heap | Advanced | DataSci]` Maintain streaming median and arbitrary quantiles. Implement t-digest or GK summary and compare error bounds with two-heap exact median.
- **DS-3** `[Sampling | Advanced | DataSci]` Implement reservoir sampling (Algorithm R and L), weighted sampling (A-Res / A-ExpJ), and sampling without replacement from a stream. Prove uniformity.
- **DS-4** `[Sampling | Advanced | DataSci]` Implement alias method (Walker) for O(1) weighted discrete sampling. Compare with binary search on prefix sums and Fenwick tree for dynamic weights.
- **DS-5** `[Spatial Index | Advanced | DataSci]` Implement k-d tree and ball tree for k-NN; analyze the curse of dimensionality and when brute force wins.
- **DS-6** `[LSH | Advanced | DataSci]` Implement random-hyperplane LSH for cosine similarity and HNSW (hierarchical navigable small world) basics for approximate nearest neighbor search.
- **DS-7** `[Graphs | Advanced | DataSci]` Implement HNSW graph insertion and search with greedy descent through layers; analyze recall vs. efSearch.
- **DS-8** `[Sparse Data | Advanced | DataSci]` Implement CSR, CSC, and COO sparse matrix formats; sparse matrix–vector multiplication; transposition in O(nnz).
- **DS-9** `[Sparse Data | Advanced | DataSci]` Implement sparse matrix–matrix multiplication (Gustavson's algorithm) and choose a data structure for the accumulator (hash vs. dense SPA).
- **DS-10** `[Matrix | Advanced | DataSci]` Implement cache-blocked (tiled) matrix multiplication and Strassen's algorithm; empirically find the crossover size.
- **DS-11** `[Linear Algebra | Advanced | DataSci]` Implement LU, QR (Householder), and Cholesky decompositions; solve least squares and analyze numerical conditioning.
- **DS-12** `[Linear Algebra | Advanced | DataSci]` Implement power iteration and Lanczos for top eigenvectors; use it to compute PCA without forming the covariance matrix.
- **DS-13** `[Hashing | Advanced | DataSci]` Implement the hashing trick (feature hashing) with signed hashing to reduce collision bias; analyze the memory/accuracy trade-off.
- **DS-14** `[Hash Tables | Advanced | DataSci]` Implement an efficient group-by aggregation with hash aggregation vs. sort aggregation; handle spill-to-disk for high-cardinality keys.
- **DS-15** `[Joins | Advanced | DataSci]` Implement hash join, sort-merge join, and broadcast join; implement grace hash join with partitioning for datasets larger than memory.
- **DS-16** `[Columnar Storage | Advanced | DataSci]` Implement run-length, dictionary, delta, and bit-packing encodings used by Parquet; support predicate pushdown with min/max zone maps.
- **DS-17** `[Inverted / Bitmap Index | Advanced | DataSci]` Implement bitmap indexes with compression (Roaring bitmaps); implement AND/OR/NOT on compressed containers.
- **DS-18** `[Probabilistic Structures | Advanced | DataSci]` Implement HyperLogLog++, Count-Min Sketch, and MinHash. Validate their error bounds empirically on 100M-item synthetic streams.
- **DS-19** `[Trees | Advanced | DataSci]` Implement a decision tree (CART) with Gini/entropy splits; optimize split finding using sorted feature arrays and prefix sums in O(n log n) per feature.
- **DS-20** `[Trees | Advanced | DataSci]` Implement histogram-based gradient boosting split finding (LightGBM-style); explain why binning reduces complexity.
- **DS-21** `[Trees | Advanced | DataSci]` Implement random forest with out-of-bag error; parallelize tree construction.
- **DS-22** `[Heap | Advanced | DataSci]` Implement k-means with k-means++ initialization; accelerate with triangle inequality (Elkan) and compare with mini-batch k-means.
- **DS-23** `[DSU / Graphs | Advanced | DataSci]` Implement single-linkage hierarchical clustering via MST (Kruskal) and produce a dendrogram; compare with naive O(n³).
- **DS-24** `[Spatial Index | Advanced | DataSci]` Implement DBSCAN with a spatial index for neighborhood queries; analyze runtime with and without index.
- **DS-25** `[Graphs | Advanced | DataSci]` Implement label propagation and Louvain community detection; explain modularity gain computation efficiently.
- **DS-26** `[Graphs | Advanced | DataSci]` Implement PageRank / Personalized PageRank with sparse matrices and Monte Carlo random walks; compare convergence.
- **DS-27** `[Graphs | Advanced | DataSci]` Implement node2vec-style biased random walks efficiently (alias tables per edge) for graph embeddings.
- **DS-28** `[DP | Advanced | DataSci]` Implement the Viterbi algorithm for HMMs and the forward-backward algorithm; reduce memory using checkpointing.
- **DS-29** `[DP | Advanced | DataSci]` Implement dynamic time warping (DTW) with Sakoe-Chiba band and LB_Keogh lower bounds to speed up time-series search.
- **DS-30** `[Strings | Advanced | DataSci]` Implement an n-gram language model with Kneser-Ney smoothing using a compact trie; discuss memory layout for billion-token corpora.
- **DS-31** `[Trie | Advanced | DataSci]` Implement byte-pair encoding (BPE) tokenizer training with a priority queue and linked list for efficient merges; encode text in near-linear time.
- **DS-32** `[Aho-Corasick | Advanced | DataSci]` Implement entity extraction from text against a dictionary of millions of names with Aho-Corasick; handle overlapping and longest-match semantics.
- **DS-33** `[Time Series | Advanced | DataSci]` Implement sliding-window aggregates (min, max, median, distinct count) for time series with monotonic deques, two heaps, and segment trees.
- **DS-34** `[Time Series | Advanced | DataSci]` Implement a time-series database index: time-partitioned chunks, delta-of-delta timestamp compression, Gorilla XOR float compression.
- **DS-35** `[Segment Tree | Advanced | DataSci]` Implement a segment tree supporting range statistics (mean, variance, min, max) with mergeable summaries.
- **DS-36** `[Fenwick Tree | Advanced | DataSci]` Compute the Kendall tau correlation / count inversions in O(n log n) using BIT; compute Spearman rank correlation with tie handling.
- **DS-37** `[Sorting | Advanced | DataSci]` Implement external merge sort for datasets that do not fit in RAM; add replacement selection for longer runs.
- **DS-38** `[Streaming | Advanced | DataSci]` Detect concept drift in a data stream with ADWIN (adaptive windowing) using exponential histograms.
- **DS-39** `[Streaming | Advanced | DataSci]` Maintain exact and approximate top-k over sliding windows (Space-Saving + lazy deletion).
- **DS-40** `[Optimization | Advanced | DataSci]` Implement stochastic gradient descent with sparse updates (lazy regularization) for logistic regression over high-dimensional sparse features.
- **DS-41** `[Optimization | Advanced | DataSci]` Implement L-BFGS with a two-loop recursion using a circular buffer of the last m updates.
- **DS-42** `[Automatic Differentiation | Advanced | DataSci]` Implement reverse-mode autodiff: build a computation DAG, topologically sort, and backpropagate gradients; handle node reuse correctly.
- **DS-43** `[Graphs | Advanced | DataSci]` Optimize a computation graph: common subexpression elimination via hashing, operator fusion via graph pattern matching, and memory planning with interval graph coloring.
- **DS-44** `[Interval Scheduling | Advanced | DataSci]` Plan tensor memory reuse in a neural network as interval-graph coloring / best-fit allocation over lifetimes.
- **DS-45** `[Hashing | Advanced | DataSci]` Implement entity resolution / deduplication at scale: blocking with LSH, pairwise similarity (Jaro-Winkler), and transitive closure with DSU.
- **DS-46** `[Heap | Advanced | DataSci]` Implement top-k retrieval using WAND / Block-Max WAND for ranked search with early termination.
- **DS-47** `[Bit Manipulation | Advanced | DataSci]` Implement Hamming-distance search (multi-index hashing) for binary embeddings and perceptual image hashes (pHash).
- **DS-48** `[Quantization | Advanced | DataSci]` Implement product quantization for vector compression, with asymmetric distance computation tables; combine with an inverted file index (IVF-PQ).
- **DS-49** `[Randomized Algorithms | Advanced | DataSci]` Implement randomized SVD / sketching (Johnson-Lindenstrauss) and verify distance preservation empirically.
- **DS-50** `[Probability | Advanced | DataSci]` Implement the Metropolis-Hastings and Gibbs sampler; discuss data structures for efficient proposal distributions.
- **DS-51** `[Graphs | Advanced | DataSci]` Implement a Bayesian network inference via variable elimination; choose an elimination order via greedy min-fill heuristics (graph triangulation).
- **DS-52** `[Window Functions | Advanced | DataSci]` Implement SQL window functions (running total, rank, lag/lead, moving median) over partitions with efficient incremental structures.
- **DS-53** `[Skyline / Pareto | Advanced | DataSci]` Compute the Pareto frontier / skyline of multi-objective points in O(n log n) in 2D and with divide and conquer in higher dimensions.
- **DS-54** `[Sampling | Advanced | DataSci]` Implement stratified sampling and importance sampling with a Fenwick tree for dynamic weights; handle weight updates online.
- **DS-55** `[Distributed | Advanced | DataSci]` Implement MapReduce-style word count, inverted index, and PageRank; design combiners to reduce shuffle size.
- **DS-56** `[Distributed | Advanced | DataSci]` Implement a parallel prefix sum (scan) with Blelloch's algorithm and use it for stream compaction and radix sort on GPU-like models.
- **DS-57** `[Dimensionality | Advanced | DataSci]` Implement t-SNE / UMAP's neighbor graph construction efficiently using vantage-point trees or NN-descent.
- **DS-58** `[Trees | Expert | DataSci]` Implement Isolation Forest for anomaly detection; analyze path-length expectations using BST analogies.
- **DS-59** `[Segment Tree | Advanced | DataSci]` Maintain a rolling correlation matrix over streaming multivariate data with incremental updates.
- **DS-60** `[Hashing | Advanced | DataSci]` Implement a feature store lookup layer: point-in-time-correct joins with as-of semantics using sorted arrays and binary search.

---

## 7. Advanced: Embedded Development

> Focus: constrained memory, determinism, real-time guarantees, hardware interaction, interrupts, and power. Assume no heap unless stated.

- **EMB-1** `[Ring Buffer | Advanced | Embedded]` Implement a lock-free single-producer single-consumer ring buffer safe between an ISR and the main loop (memory barriers, `volatile` pitfalls, power-of-two masking).
- **EMB-2** `[Ring Buffer | Advanced | Embedded]` Extend it to a multi-byte message queue with variable-length frames and overwrite-on-full policy; ensure atomicity without disabling interrupts for long.
- **EMB-3** `[Memory Allocators | Advanced | Embedded]` Implement a fixed-block memory pool with O(1) alloc/free, canary-based corruption detection, and usage statistics. No heap, no fragmentation.
- **EMB-4** `[Memory Allocators | Advanced | Embedded]` Implement a TLSF (two-level segregated fit) allocator giving O(1) deterministic allocation; explain the bitmap first-level/second-level index.
- **EMB-5** `[Memory Allocators | Advanced | Embedded]` Implement a buddy allocator; compute internal fragmentation and show coalescing.
- **EMB-6** `[Memory Allocators | Advanced | Embedded]` Implement a stack (arena/bump) allocator with checkpoint/rollback for per-frame temporary data.
- **EMB-7** `[Scheduling | Advanced | Embedded]` Implement a cooperative round-robin scheduler and then a preemptive fixed-priority scheduler with context-switch pseudocode for Cortex-M (PendSV).
- **EMB-8** `[Scheduling | Advanced | Embedded]` Implement a ready queue with O(1) highest-priority lookup using a bitmap and `CLZ`; support priority inheritance to avoid priority inversion.
- **EMB-9** `[Scheduling | Advanced | Embedded]` Analyze schedulability: implement Rate Monotonic response-time analysis and EDF utilization test; compute worst-case response times for a task set.
- **EMB-10** `[Timers | Advanced | Embedded]` Implement a software timer wheel (hashed hierarchical) for thousands of timeouts with O(1) start/stop; handle 32-bit tick rollover correctly.
- **EMB-11** `[Timers | Advanced | Embedded]` Write rollover-safe time comparison macros (`(int32_t)(a - b) < 0`) and prove correctness for wraparound.
- **EMB-12** `[Heap | Advanced | Embedded]` Implement a static (array-backed) priority queue with bounded capacity for event dispatching; discuss worst-case timing of push/pop.
- **EMB-13** `[State Machines | Advanced | Embedded]` Implement a table-driven hierarchical state machine (HSM) with entry/exit actions and event queues. Compare with switch-case and function-pointer approaches in ROM/RAM.
- **EMB-14** `[Bit Manipulation | Advanced | Embedded]` Implement bit-banding / bitfield-safe register access macros; explain read-modify-write hazards with ISRs and how to make them atomic (LDREX/STREX or interrupt masking).
- **EMB-15** `[Bit Manipulation | Advanced | Embedded]` Implement fast population count, find-first-set, and bit reversal with and without hardware instructions; compare cycle counts on Cortex-M0 vs M4.
- **EMB-16** `[Math | Advanced | Embedded]` Implement fixed-point arithmetic (Q15/Q31): multiplication with saturation, division, and square root. Analyze overflow and rounding error.
- **EMB-17** `[Math | Advanced | Embedded]` Implement CORDIC for sin/cos/atan2 using only shifts and adds; precompute the angle table and choose the iteration count for the required precision.
- **EMB-18** `[Math | Advanced | Embedded]` Implement a lookup table with linear interpolation for a nonlinear sensor (e.g., thermistor); choose table size vs. error; place in flash.
- **EMB-19** `[DSP | Advanced | Embedded]` Implement FIR and IIR (biquad) filters in fixed-point with circular buffers; analyze stability and quantization noise.
- **EMB-20** `[DSP | Advanced | Embedded]` Implement an in-place radix-2 FFT with bit-reversal permutation on a microcontroller with 8 KB RAM; use fixed-point with block floating point scaling.
- **EMB-21** `[Filtering | Advanced | Embedded]` Implement a Kalman filter (1D and 2D) in fixed-point; discuss covariance matrix symmetry maintenance and numerical issues.
- **EMB-22** `[Control | Advanced | Embedded]` Implement a PID controller with anti-windup, derivative filtering, and bumpless transfer; ensure deterministic execution time.
- **EMB-23** `[Error Detection | Advanced | Embedded]` Implement table-driven CRC-8/16/32 and a space-optimized nibble-table version; compare flash usage and speed.
- **EMB-24** `[Error Correction | Advanced | Embedded]` Implement Hamming (7,4) / SECDED for memory protection and Reed-Solomon for flash storage; analyze correctable error counts.
- **EMB-25** `[Protocols | Advanced | Embedded]` Implement a byte-stuffed framing protocol (SLIP/COBS) with a streaming decoder state machine and CRC; handle noise and resynchronization.
- **EMB-26** `[Protocols | Advanced | Embedded]` Implement a minimal reliable transport over UART: sequence numbers, ACK/NACK, sliding window with retransmit timers, and small fixed buffers.
- **EMB-27** `[Parsing | Advanced | Embedded]` Implement a zero-allocation JSON or CBOR parser (tokenizer-style, like jsmn) for configuration messages on a 32 KB RAM device.
- **EMB-28** `[Strings | Advanced | Embedded]` Implement `printf`-like formatting without heap and without float support, with configurable footprint; analyze stack usage.
- **EMB-29** `[Filesystems | Expert | Embedded]` Implement a wear-leveling flash translation layer: logical→physical mapping, erase-count balancing, garbage collection, and power-loss-safe metadata updates.
- **EMB-30** `[Filesystems | Expert | Embedded]` Implement a log-structured key-value store on NOR/NAND flash with CRC-protected records and atomic commit (like a minimal LittleFS/NVS).
- **EMB-31** `[Filesystems | Advanced | Embedded]` Implement a power-fail-safe configuration store using double-buffered pages with sequence numbers and validity markers.
- **EMB-32** `[Bootloader | Advanced | Embedded]` Design a dual-bank firmware update scheme with rollback, image signature verification (hash + signature), and anti-rollback counters.
- **EMB-33** `[Delta Updates | Advanced | Embedded]` Implement a bsdiff-style delta patch applier that works with a small RAM buffer (streaming, in-place update).
- **EMB-34** `[Compression | Advanced | Embedded]` Implement a tiny LZ77/heatshrink decompressor with a 256-byte window for firmware images and logs.
- **EMB-35** `[Interrupts | Advanced | Embedded]` Design the top-half/bottom-half pattern: ISR enqueues events into a lock-free queue and a deferred handler processes them. Analyze worst-case interrupt latency and jitter.
- **EMB-36** `[Concurrency | Advanced | Embedded]` Implement a mutex with priority inheritance, a counting semaphore, and an event-flag group on a toy RTOS; show a priority inversion scenario and the fix.
- **EMB-37** `[Concurrency | Advanced | Embedded]` Implement a lock-free stack or queue using atomic CAS on Cortex-M (LDREX/STREX); discuss ABA and why Cortex-M0 lacks exclusive instructions.
- **EMB-38** `[DMA | Advanced | Embedded]` Implement a double-buffer (ping-pong) DMA scheme for ADC sampling with half-complete and complete callbacks; avoid data races and cache coherency issues.
- **EMB-39** `[Memory Layout | Advanced | Embedded]` Given a linker map, compute stack and heap high-water marks; implement stack painting to detect overflow and worst-case stack analysis using the call graph (static analysis).
- **EMB-40** `[Graphs | Advanced | Embedded]` Compute worst-case stack usage from a function call graph, handling recursion and function pointers conservatively.
- **EMB-41** `[Power | Advanced | Embedded]` Design a tickless idle scheduler: compute the next wake-up time from timer and task queues, program the low-power timer, and handle drift compensation.
- **EMB-42** `[Sensors | Advanced | Embedded]` Implement sensor fusion (complementary filter / Madgwick) with quaternion math in fixed-point; ensure normalization without `sqrt` where possible (fast inverse sqrt).
- **EMB-43** `[Sorting | Advanced | Embedded]` Choose and implement an in-place, non-recursive sort with bounded worst-case time and stack (heapsort or iterative introsort) for real-time constraints; justify against quicksort.
- **EMB-44** `[Hashing | Advanced | Embedded]` Implement a static open-addressing hash table with no dynamic allocation and bounded probe length; compute worst-case lookup time for certification.
- **EMB-45** `[Trie | Advanced | Embedded]` Implement a compact command parser/CLI using a static trie or perfect hash in ROM; support auto-completion with minimal RAM.
- **EMB-46** `[Graphs | Advanced | Embedded]` Implement routing in a mesh sensor network (AODV/RPL-like) with limited routing table size and LRU eviction; analyze memory vs. reachability.
- **EMB-47** `[Cryptography | Advanced | Embedded]` Implement AES-128 on an 8-bit MCU with a small S-box footprint; compare table-based vs. computed S-box, including side-channel and flash trade-offs.
- **EMB-48** `[Cryptography | Advanced | Embedded]` Implement a secure boot chain of trust: hash the image in streaming chunks, verify an ECDSA/Ed25519 signature, and store keys in write-protected memory.
- **EMB-49** `[Random | Advanced | Embedded]` Build an entropy pool from ADC noise / jitter with whitening (von Neumann extractor, hash conditioning) and health tests (repetition count, adaptive proportion).
- **EMB-50** `[Real-Time | Advanced | Embedded]` Prove an O(1) worst-case bound for every operation in your event loop (no unbounded loops, no malloc) and demonstrate with cycle-count measurements.
- **EMB-51** `[Queue | Advanced | Embedded]` Implement a message-passing mailbox between tasks with copy-less ownership transfer (pool handles) and timeouts.
- **EMB-52** `[Watchdog | Advanced | Embedded]` Design a multi-task watchdog supervisor: each task checks in with a bitmask; the supervisor only feeds the hardware watchdog when all checks pass; record the failure cause in no-init RAM.
- **EMB-53** `[Bit Manipulation | Advanced | Embedded]` Implement a bitset-based GPIO/event multiplexer: debounce 64 inputs in parallel using bit-sliced counters (vertical counters).
- **EMB-54** `[Geometry | Advanced | Embedded]` Implement Bresenham line/circle and a scanline polygon fill for an LCD with a limited line-buffer; discuss integer-only arithmetic.
- **EMB-55** `[Graphs | Advanced | Embedded]` Implement A* path planning for a small robot on a 64×64 occupancy grid using a bucketed priority queue and a static node pool (no heap).
- **EMB-56** `[Matrix | Advanced | Embedded]` Implement a sparse-aware, in-place matrix inversion/solve for small systems (≤ 6×6) with fixed-point or float, and bound worst-case timing.
- **EMB-57** `[Time | Advanced | Embedded]` Implement a monotonic 64-bit time from a 32-bit hardware counter, safe against reads during overflow ISR; implement RTC conversions (Unix time ↔ calendar) without `time.h`.
- **EMB-58** `[Strings | Advanced | Embedded]` Implement UTF-8 validation and decoding with constant memory for display drivers; handle truncated and overlong sequences.
- **EMB-59** `[Linked List | Advanced | Embedded]` Implement intrusive doubly linked lists (Linux-kernel `list_head` style) and `container_of`; use them for O(1) removal of tasks from any queue.
- **EMB-60** `[Verification | Expert | Embedded]` Write property-based tests / invariants for your ring buffer and allocator (no overlap, no leak, bounded time) and run them on host plus on-target with cycle counters.

---

## 8. Capstone / System-Level Problems

- **CAP-1** `[System Design + DSA | Expert | Web]` Design and implement a mini Redis: strings, lists, sets, sorted sets (skip list), TTL (min-heap + lazy eviction), append-only persistence, and pub/sub.
- **CAP-2** `[System Design + DSA | Expert | Web]` Design a distributed rate limiter with a sliding-window counter, local token caches, and eventual consistency; bound over-admission error.
- **CAP-3** `[System Design + DSA | Expert | Web]` Build a search engine: crawler frontier (priority queue + politeness), dedup (SimHash), inverted index with compression (variable-byte, PForDelta), ranking, and query serving.
- **CAP-4** `[System Design + DSA | Expert | Security]` Build a mini intrusion detection system: packet parsing, flow table with LRU eviction, signature matching (Aho-Corasick), anomaly detection (sketches + entropy), and alert correlation.
- **CAP-5** `[System Design + DSA | Expert | Security]` Build a password manager core: key derivation (Argon2/PBKDF2), authenticated encryption, searchable encrypted index, and secure memory handling (zeroization).
- **CAP-6** `[System Design + DSA | Expert | Security]` Implement a blockchain mini-ledger: Merkle trees, proof-of-work, UTXO set as a hash table, fork choice with longest-chain rule, and reorg handling.
- **CAP-7** `[System Design + DSA | Expert | DataSci]` Build a mini columnar analytics engine: encodings, zone maps, vectorized filter/aggregate, hash join, and a cost-based query planner using histograms.
- **CAP-8** `[System Design + DSA | Expert | DataSci]` Build a vector database: HNSW or IVF-PQ index, metadata filtering with bitmaps, hybrid search (BM25 + vector), and incremental updates with tombstones and compaction.
- **CAP-9** `[System Design + DSA | Expert | DataSci]` Build a streaming analytics pipeline: windowed aggregations, late-data handling with watermarks, exactly-once semantics via idempotent state, and sketches for high-cardinality metrics.
- **CAP-10** `[System Design + DSA | Expert | Embedded]` Build a mini RTOS kernel: scheduler, mutexes with priority inheritance, queues, timers, memory pool, tickless idle, and stack overflow detection, targeting a Cortex-M simulator.
- **CAP-11** `[System Design + DSA | Expert | Embedded]` Build an OTA-updatable IoT sensor firmware: sensor sampling pipeline (DMA + ring buffers + filters), compressed local storage on flash with wear leveling, secure boot + delta updates, and power-aware scheduling.
- **CAP-12** `[System Design + DSA | Expert | Embedded + Security]` Build a hardened bootloader and secure firmware update protocol: authenticated transport, anti-rollback, key rotation, and fault-injection-resistant checks (redundant comparisons, random delays).
- **CAP-13** `[System Design + DSA | Expert | Web + DataSci]` Build a real-time recommendation service: feature store with point-in-time joins, ANN candidate retrieval, re-ranking with a gradient-boosted model, caching with TTL + LRU, and an A/B allocation layer.
- **CAP-14** `[System Design + DSA | Expert | Web + Security]` Build an API gateway: trie-based routing, JWT verification with key caching, per-tenant rate limiting, circuit breakers, Bloom-filter token revocation, and audit logging with hash chaining.
- **CAP-15** `[System Design + DSA | Expert | General]` Build a version-control system core: content-addressable object store, Merkle DAG of commits, three-way merge using LCA and diff3, packfile delta compression, and garbage collection via reachability.

---

## 9. Topic Index

| Topic | Where to find it |
|---|---|
| Complexity Analysis | BEG-1–4 |
| Math / Number Theory / Combinatorics | BEG-5–11, ADV-76–85, SEC-5–7, SEC-59 |
| Bit Manipulation | BEG-12–16, BEG-82, BEG-88–89, INT-142, INT-151, ADV-61, EMB-14–15 |
| Arrays / Prefix Sums / Difference Arrays | BEG-17–26, INT-10–15 |
| Strings / String Algorithms | BEG-27–34, ADV-66–75 |
| Hash Tables / Hashing | BEG-35–39, INT-16–21, ADV-95–97, WEB-5, SEC-1–4, SEC-30–31 |
| Two Pointers / Sliding Window | INT-1–9, WEB-4, SEC-25 |
| Sorting / Searching / Binary Search | BEG-40–44, INT-22–32, DS-37, EMB-43 |
| Recursion / Backtracking | BEG-45–49, INT-50–58, ADV-101 |
| Linked Lists | BEG-50–55, INT-33–40, EMB-59 |
| Stack / Queue / Deque / Monotonic | BEG-56–61, INT-41–49, EMB-1–2 |
| Greedy | INT-59–66 |
| Binary Trees / BST / Balanced Trees | BEG-62–68, INT-67–78, ADV-10–14 |
| Heaps / Priority Queues | INT-79–85, ADV-15–16, EMB-12 |
| Tries / Aho-Corasick | INT-86–90, ADV-17–18, WEB-1, WEB-10, SEC-16–17 |
| Segment Tree / Fenwick / Sparse Table / Sqrt | ADV-1–9, DS-35–36, WEB-38 |
| Dynamic Programming | INT-91–106, ADV-52–65, DS-28–29 |
| Graphs (BFS/DFS/SP/MST/Flow/SCC) | BEG-73–76, INT-107–122, ADV-33–51 |
| Union-Find | INT-119–120, ADV-19–20, DS-23, DS-45 |
| Tree Algorithms (LCA, HLD, Centroid) | ADV-21–26 |
| Intervals / Geometry | INT-123–125, ADV-86, ADV-110–112 |
| Probabilistic Structures / Sketches | ADV-88–94, WEB-3, SEC-15, DS-18 |
| Randomized / Sampling / Streaming | ADV-88, ADV-103, DS-1–4, DS-38–39 |
| Concurrency / Lock-free | ADV-106–107, EMB-35–37 |
| System Design with DSA | INT-126–129, ADV-115–118, CAP-1–15 |
| Web Development | INT-130–136, WEB-1–50 |
| Cybersecurity | BEG-80–82, INT-137–142, SEC-1–60 |
| Data Science | BEG-83–85, INT-143–149, DS-1–60 |
| Embedded Development | BEG-86–89, INT-150–156, EMB-1–60 |

---

*Total: 89 Beginner · 156 Intermediate · 118 Advanced (core) · 50 Web · 60 Security · 60 Data Science · 60 Embedded · 15 Capstone = **608 questions**.*

"""Single Number: Given a non-empty integer array where every element appears twice except one, find the single element using linear time and constant extra space."""
def q1():
    nums = list(map(int, input("Enter numbers: ").split()))
    x = 0
    for n in nums:
        x ^= n
    print(x)


"""Find Palindromes in a Given Range: Given m and n, print all numbers in the inclusive range that read the same forward and backward."""
def q2():
    m, n = map(int, input("Enter m and n: ").split())
    print([x for x in range(m, n + 1) if str(x) == str(x)[::-1]])


"""Regular Expression Matching: Given a string s and pattern p, determine whether the entire string matches the pattern. Support '.' for any character and '*' for zero or more occurrences of the preceding character."""
def q3():
    import re
    s = input("Enter string: ")
    p = input("Enter pattern: ")
    print(bool(re.fullmatch(p, s)))


"""Decode Ways with Pattern Generation: Given a digit string, count all valid decodings using 1=A through 26=Z, and print every decoded string. No decoding may contain a segment beginning with zero."""
def q4():
    s = input("Enter digits: ")
    results = []
    def decode(i, current):
        if i == len(s):
            results.append(current)
            return
        if s[i] != "0":
            decode(i + 1, current + chr(int(s[i]) + 64))
        if i + 1 < len(s) and s[i] != "0" and 10 <= int(s[i:i + 2]) <= 26:
            decode(i + 2, current + chr(int(s[i:i + 2]) + 64))
    decode(0, "")
    print("Total Ways:", len(results))
    print("Decoded Strings:")
    print("\\n".join(results) if results else "None")


"""Balanced Binary Tree: Given a binary tree, determine whether the height difference between the left and right subtrees of every node is at most one."""
def q5():
    class Node:
        def __init__(self, value, left=None, right=None):
            self.value = value
            self.left = left
            self.right = right
    root = Node(3, Node(9), Node(20, Node(15), Node(7)))
    def height(node):
        if not node:
            return 0
        a = height(node.left)
        b = height(node.right)
        if a == -1 or b == -1 or abs(a - b) > 1:
            return -1
        return max(a, b) + 1
    print(height(root) != -1)


"""Reverse Integer: Reverse the digits of a signed 32-bit integer. Return zero if the reversed value is outside the signed 32-bit range."""
def q6():
    x = int(input("Enter integer: "))
    sign = -1 if x < 0 else 1
    value = int(str(abs(x))[::-1]) * sign
    print(value if -2**31 <= value <= 2**31 - 1 else 0)


"""Minimize Maximum Consecutive Zeros with Construction: For binary strings of length L containing exactly K ones, generate every valid string, find each longest zero block, and print the arrangements that minimize that maximum block."""
def q7():
    from itertools import combinations
    length, k = map(int, input("Enter L and K: ").split())
    strings = []
    for positions in combinations(range(length), k):
        bits = ["0"] * length
        for p in positions:
            bits[p] = "1"
        strings.append("".join(bits))
    def longest_zero(s):
        return max((len(part) for part in s.split("1")), default=0)
    values = [(s, longest_zero(s)) for s in strings]
    for s, z in values:
        print(s, "-> max zeros =", z)
    best = min(z for s, z in values)
    print("Optimal Arrangements:", [s for s, z in values if z == best])
    print("Minimum Longest Zero Block:", best)


"""Merge Triplets to Form Target Triplet: Given triplets and a target, determine whether the target triplet can be obtained by combining triplets using the maximum value in each of the three positions."""
def q8():
    triplets = [[2, 5, 3], [1, 8, 4], [1, 7, 5]]
    target = [2, 7, 5]
    found = [False, False, False]
    for t in triplets:
        if any(t[i] > target[i] for i in range(3)):
            continue
        for i in range(3):
            if t[i] == target[i]:
                found[i] = True
    print(all(found))


"""Palindromic Substrings with Pattern Listing: Count and print every palindromic substring of a given string. Count duplicates at different positions separately."""
def q9():
    s = input("Enter string: ")
    found = []
    for i in range(len(s)):
        for j in range(i + 1, len(s) + 1):
            part = s[i:j]
            if part == part[::-1]:
                found.append(part)
    print("Total Count:", len(found))
    print("Palindromic Substrings:")
    print("\\n".join(found))


"""Kth Smallest Element in a BST: Given a binary search tree and k, return the kth smallest value using one-based indexing."""
def q10():
    class Node:
        def __init__(self, value, left=None, right=None):
            self.value, self.left, self.right = value, left, right
    root = Node(8, Node(3, Node(1), Node(6, Node(4), Node(7))), Node(10, None, Node(14, Node(13))))
    values = []
    def inorder(node):
        if node:
            inorder(node.left)
            values.append(node.value)
            inorder(node.right)
    inorder(root)
    k = int(input("Enter k: "))
    print(values[k - 1])


"""Missing Number: Given n distinct numbers from the range 0 to n with one number missing, find the missing number."""
def q11():
    nums = list(map(int, input("Enter numbers: ").split()))
    print(len(nums) * (len(nums) + 1) // 2 - sum(nums))


"""Coin Change: Given coin denominations and an amount, find the minimum number of coins needed to make the amount, or print -1 if it is impossible."""
def q12():
    coins = list(map(int, input("Enter coin values: ").split()))
    amount = int(input("Enter amount: "))
    dp = [amount + 1] * (amount + 1)
    dp[0] = 0
    for i in range(1, amount + 1):
        for c in coins:
            if c <= i:
                dp[i] = min(dp[i], dp[i - c] + 1)
    print(dp[amount] if dp[amount] <= amount else -1)


"""Cheapest Flights Within K Stops: Given directed flights with prices, a source, destination, and maximum number of stops k, find the cheapest valid price or -1."""
def q13():
    n = int(input("Number of cities: "))
    flights = []
    count = int(input("Number of flights: "))
    for _ in range(count):
        flights.append(list(map(int, input("from to price: ").split())))
    src, dst, k = map(int, input("Enter source destination and stops: ").split())
    prices = [float("inf")] * n
    prices[src] = 0
    for _ in range(k + 1):
        temp = prices[:]
        for a, b, cost in flights:
            if prices[a] != float("inf"):
                temp[b] = min(temp[b], prices[a] + cost)
        prices = temp
    print(prices[dst] if prices[dst] != float("inf") else -1)


"""Merge k Sorted Lists: Given k sorted linked lists, merge their values into one sorted list."""
def q14():
    lists = [[1, 4, 5], [1, 3, 4], [2, 6]]
    result = sorted(x for part in lists for x in part)
    print(result)


"""Reverse Bits: Reverse the order of all 32 bits of a given integer and print the resulting integer."""
def q15():
    n = int(input("Enter number: "))
    result = 0
    for _ in range(32):
        result = (result << 1) | (n & 1)
        n >>= 1
    print(result)


"""Separate Letters and Numbers from a String: Extract lowercase letters and digits in their original order and return them as two separate strings."""
def q16():
    s = input("Enter string: ")
    letters = "".join(c for c in s if c.isalpha())
    digits = "".join(c for c in s if c.isdigit())
    print([letters, digits])


"""Merge Intervals: Given intervals, merge all overlapping intervals and print the resulting non-overlapping intervals."""
def q17():
    intervals = eval(input("Enter intervals: "))
    intervals.sort()
    result = []
    for start, end in intervals:
        if not result or start > result[-1][1]:
            result.append([start, end])
        else:
            result[-1][1] = max(result[-1][1], end)
    print(result)


"""Maximum Product Subarray: Given an integer array, find the contiguous subarray with the largest product and print that product."""
def q18():
    nums = list(map(int, input("Enter numbers: ").split()))
    maximum = current_max = current_min = nums[0]
    for x in nums[1:]:
        if x < 0:
            current_max, current_min = current_min, current_max
        current_max = max(x, current_max * x)
        current_min = min(x, current_min * x)
        maximum = max(maximum, current_max)
    print(maximum)


"""Minimum Team Selection to Cover Required Skills: Given required skills and candidates' skill sets, find the smallest set of candidate indices that covers every required skill."""
def q19():
    skills = input("Enter required skills: ").split()
    n = int(input("Number of candidates: "))
    candidates = [set(input("Candidate skills: ").split()) for _ in range(n)]
    full = (1 << len(skills)) - 1
    masks = []
    for c in candidates:
        mask = 0
        for i, skill in enumerate(skills):
            if skill in c:
                mask |= 1 << i
        masks.append(mask)
    dp = {0: []}
    for i, mask in enumerate(masks):
        for old, team in list(dp.items()):
            new = old | mask
            if new not in dp or len(dp[new]) > len(team) + 1:
                dp[new] = team + [i]
    print(dp[full])


"""Word Break with All Segmentations: Determine whether a string can be segmented into dictionary words and print all valid segmentations. Dictionary words may be reused."""
def q20():
    s = input("Enter string: ")
    words = input("Enter dictionary words: ").split()
    results = []
    def split_words(i, path):
        if i == len(s):
            results.append(" ".join(path))
            return
        for word in words:
            if s.startswith(word, i):
                split_words(i + len(word), path + [word])
    split_words(0, [])
    print("Can Segment:", bool(results))
    print("\\n".join(results) if results else "None")


"""Number of 1 Bits: Given a positive integer, count the set bits in its binary representation."""
def q21():
    n = int(input("Enter number: "))
    print(bin(n).count("1"))


"""Midpoint of Line Segment: Given two endpoints (x1, y1) and (x2, y2), calculate and print the midpoint coordinates."""
def q22():
    x1, y1, x2, y2 = map(float, input("Enter x1 y1 x2 y2: ").split())
    print(((x1 + x2) / 2, (y1 + y2) / 2))


"""Sum of Cubes in a Given Range: Given integers a and b, calculate the sum of the cubes of all integers from a through b, inclusive."""
def q23():
    a, b = map(int, input("Enter a and b: ").split())
    print(sum(x ** 3 for x in range(a, b + 1)))


"""Closest Pair of Points: Given points in a two-dimensional plane, find the minimum Euclidean distance between any two distinct points."""
def q24():
    import math
    n = int(input("Number of points: "))
    points = [tuple(map(int, input("Enter x y: ").split())) for _ in range(n)]
    best = float("inf")
    for i in range(n):
        for j in range(i + 1, n):
            d = (points[i][0] - points[j][0]) ** 2 + (points[i][1] - points[j][1]) ** 2
            best = min(best, d)
    print(math.sqrt(best))


"""Count Trailing Zeros in Binary: Given a positive integer, count the consecutive zero bits starting from the rightmost bit."""
def q25():
    n = int(input("Enter positive number: "))
    print((n & -n).bit_length() - 1)


"""Sum of Unique Elements: Find and print the elements that occur exactly once in an integer array, and calculate their sum."""
def q26():
    from collections import Counter
    nums = list(map(int, input("Enter numbers: ").split()))
    unique = [x for x, count in Counter(nums).items() if count == 1]
    print("Unique Elements:", unique if unique else "None")
    print("Sum:", sum(unique))


"""Invert Binary Tree: Given the root of a binary tree, swap the left and right subtrees at every node and print the inverted tree."""
def q27():
    class Node:
        def __init__(self, value, left=None, right=None):
            self.value, self.left, self.right = value, left, right
    root = Node(4, Node(2, Node(1), Node(3)), Node(7, Node(6), Node(9)))
    def invert(node):
        if node:
            node.left, node.right = invert(node.right), invert(node.left)
            return node
    invert(root)
    result = []
    queue = [root]
    while queue:
        node = queue.pop(0)
        result.append(node.value if node else None)
        if node:
            queue.extend([node.left, node.right])
    while result and result[-1] is None:
        result.pop()
    print(result)


"""Valid Anagram: Given two lowercase strings, determine whether one is an anagram of the other."""
def q28():
    s = input("Enter first string: ")
    t = input("Enter second string: ")
    print(sorted(s) == sorted(t))


"""Happy Number: Repeatedly replace a positive integer with the sum of the squares of its digits. Determine whether the process reaches 1."""
def q29():
    n = int(input("Enter number: "))
    seen = set()
    while n != 1 and n not in seen:
        seen.add(n)
        n = sum(int(d) ** 2 for d in str(n))
    print(n == 1)


"""Set Matrix Zeroes: In a matrix, if an element is zero, set its entire row and column to zero."""
def q30():
    matrix = eval(input("Enter matrix: "))
    rows = {i for i in range(len(matrix)) if 0 in matrix[i]}
    cols = {j for j in range(len(matrix[0])) if any(matrix[i][j] == 0 for i in range(len(matrix)))}
    for i in range(len(matrix)):
        for j in range(len(matrix[0])):
            if i in rows or j in cols:
                matrix[i][j] = 0
    print(matrix)


"""Card Probability Analysis: Given drawn cards from a standard deck, calculate the probabilities of drawing an ace, face card, red card, and black card, and identify the most frequent of the first three categories."""
def q31():
    cards = input("Enter cards separated by spaces: ").upper().split()
    total = len(cards)
    ace = sum(c.startswith("A") for c in cards)
    face = sum(c[:-1] in ("J", "Q", "K") for c in cards)
    red = sum(c[-1] in ("H", "D") for c in cards)
    black = sum(c[-1] in ("C", "S") for c in cards)
    counts = {"Ace": ace, "Face": face, "Red": red}
    print("P(Ace) =", ace / total)
    print("P(Face) =", face / total)
    print("P(Red) =", red / total)
    print("Most Frequent Category:", max(counts, key=counts.get))
    print("P(Black) =", black / total)


"""Toggle K-th Bit: Given an integer n and bit position k, toggle that bit using XOR and print the resulting integer."""
def q32():
    n, k = map(int, input("Enter n and bit position k: ").split())
    print(n ^ (1 << k))


"""Plus One: Given an integer represented as an array of digits, increment it by one and print the resulting digit array."""
def q33():
    digits = list(map(int, input("Enter digits: ").split()))
    for i in range(len(digits) - 1, -1, -1):
        if digits[i] < 9:
            digits[i] += 1
            break
        digits[i] = 0
    else:
        digits.insert(0, 1)
    print(digits)


"""String Transformation with Given Substring: Find the specified substring in a lowercase string and replace each character in that substring with its previous alphabet character, with a wrapping to z for a."""
def q34():
    s = input("Enter string: ")
    sub = input("Enter substring: ")
    changed = "".join("z" if c == "a" else chr(ord(c) - 1) for c in sub)
    print(s.replace(sub, changed, 1))


"""Trapping Rain Water: Given bar heights, calculate the total amount of rainwater that can be trapped between the bars."""
def q35():
    height = list(map(int, input("Enter heights: ").split()))
    left, right = 0, len(height) - 1
    water = 0
    left_max = right_max = 0
    while left < right:
        if height[left] < height[right]:
            left_max = max(left_max, height[left])
            water += left_max - height[left]
            left += 1
        else:
            right_max = max(right_max, height[right])
            water += right_max - height[right]
            right -= 1
    print(water)


"""Generate Parentheses: Given n pairs of parentheses, generate all combinations that are correctly balanced."""
def q36():
    n = int(input("Enter pairs: "))
    result = []
    def generate(s, open_count, close_count):
        if len(s) == 2 * n:
            result.append(s)
            return
        if open_count < n:
            generate(s + "(", open_count + 1, close_count)
        if close_count < open_count:
            generate(s + ")", open_count, close_count + 1)
    generate("", 0, 0)
    print(result)


"""Spiral Matrix: Given a matrix, print all its elements in clockwise spiral order."""
def q37():
    matrix = eval(input("Enter matrix: "))
    result = []
    top, bottom, left, right = 0, len(matrix) - 1, 0, len(matrix[0]) - 1
    while top <= bottom and left <= right:
        result.extend(matrix[top][left:right + 1])
        top += 1
        for i in range(top, bottom + 1):
            result.append(matrix[i][right])
        right -= 1
        if top <= bottom:
            result.extend(matrix[bottom][left:right + 1][::-1])
            bottom -= 1
        if left <= right:
            for i in range(bottom, top - 1, -1):
                result.append(matrix[i][left])
            left += 1
    print(result)


"""Container With Most Water: Given vertical line heights, find the maximum water area that can be held between any two lines."""
def q38():
    height = list(map(int, input("Enter heights: ").split()))
    left, right, best = 0, len(height) - 1, 0
    while left < right:
        best = max(best, (right - left) * min(height[left], height[right]))
        if height[left] < height[right]:
            left += 1
        else:
            right -= 1
    print(best)


"""Matrix Chain Multiplication: Given matrix dimensions, find the minimum scalar multiplication cost and print an optimal parenthesization."""
def q39():
    p = list(map(int, input("Enter dimensions: ").split()))
    n = len(p) - 1
    dp = [[0] * n for _ in range(n)]
    split = [[0] * n for _ in range(n)]
    for length in range(2, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            dp[i][j] = float("inf")
            for k in range(i, j):
                cost = dp[i][k] + dp[k + 1][j] + p[i] * p[k + 1] * p[j + 1]
                if cost < dp[i][j]:
                    dp[i][j] = cost
                    split[i][j] = k
    def order(i, j):
        if i == j:
            return "A" + str(i + 1)
        k = split[i][j]
        return "(" + order(i, k) + " x " + order(k + 1, j) + ")"
    print("Minimum Cost:", dp[0][n - 1])
    print("Optimal Parenthesization:", order(0, n - 1))


"""Validate and Complete a 9x9 Sudoku Board: Check the filled cells for Sudoku rule violations. If valid, solve the board and print the completed grid; otherwise report why it is invalid."""
def q40():
    board = [list(input("Enter row of 9 digits/dots: ").strip()) for _ in range(9)]
    def valid(r, c, ch):
        for i in range(9):
            if board[r][i] == ch or board[i][c] == ch:
                return False
        br, bc = 3 * (r // 3), 3 * (c // 3)
        for i in range(br, br + 3):
            for j in range(bc, bc + 3):
                if board[i][j] == ch:
                    return False
        return True
    for r in range(9):
        for c in range(9):
            ch = board[r][c]
            if ch != ".":
                board[r][c] = "."
                if not valid(r, c, ch):
                    print("Invalid Sudoku")
                    return
                board[r][c] = ch
    def solve():
        for r in range(9):
            for c in range(9):
                if board[r][c] == ".":
                    for ch in "123456789":
                        if valid(r, c, ch):
                            board[r][c] = ch
                            if solve():
                                return True
                            board[r][c] = "."
                    return False
        return True
    print("Valid Sudoku:", solve())
    for row in board:
        print(" ".join(row))


"""Find All Words in Grid: Given a character grid and a list of words, find all words that can be formed by moving up, down, left, or right without reusing a cell."""
def q41():
    board = eval(input("Enter character grid: "))
    words = input("Enter words separated by spaces: ").split()
    m, n = len(board), len(board[0])
    found = []
    def search(word, r, c, index, used):
        if index == len(word):
            return True
        if r < 0 or r >= m or c < 0 or c >= n or (r, c) in used or board[r][c] != word[index]:
            return False
        used.add((r, c))
        result = any(search(word, r + dr, c + dc, index + 1, used) for dr, dc in ((1,0),(-1,0),(0,1),(0,-1)))
        used.remove((r, c))
        return result
    for word in words:
        if any(search(word, r, c, 0, set()) for r in range(m) for c in range(n)):
            found.append(word)
    print(found)


"""House Robber: Given the amount of money in each house, find the maximum amount that can be robbed without robbing adjacent houses."""
def q42():
    nums = list(map(int, input("Enter house values: ").split()))
    prev2 = prev1 = 0
    for x in nums:
        prev2, prev1 = prev1, max(prev1, prev2 + x)
    print(prev1)


"""Find Euler Path: Given an undirected graph, determine whether an Euler path exists. Print node degrees, odd-degree nodes, a starting node, and an Euler path when possible."""
def q43():
    n = int(input("Number of vertices: "))
    m = int(input("Number of edges: "))
    graph = [[] for _ in range(n)]
    degree = [0] * n
    for _ in range(m):
        u, v = map(int, input("Enter edge: ").split())
        graph[u].append(v)
        graph[v].append(u)
        degree[u] += 1
        degree[v] += 1
    odd = [i for i, d in enumerate(degree) if d % 2]
    start = odd[0] if len(odd) == 2 else next((i for i, d in enumerate(degree) if d), 0)
    stack, path = [start], []
    while stack:
        v = stack[-1]
        if graph[v]:
            u = graph[v].pop()
            graph[u].remove(v)
            stack.append(u)
        else:
            path.append(stack.pop())
    connected = len(path) == m + 1
    print("Node Degrees:", degree)
    print("Odd Degree Nodes:", odd)
    print("Euler Path Exists:", connected and len(odd) in (0, 2))
    if connected and len(odd) in (0, 2):
        print("Euler Path:", path[::-1])


"""Rotate Image: Rotate an n x n matrix 90 degrees clockwise in place, without creating another matrix."""
def q44():
    matrix = eval(input("Enter square matrix: "))
    n = len(matrix)
    for i in range(n):
        for j in range(i + 1, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
    for row in matrix:
        row.reverse()
    print(matrix)


"""Climbing Stairs with Patterns: Given n stairs and the ability to climb one or two steps at a time, count and print all possible step patterns."""
def q45():
    n = int(input("Enter number of stairs: "))
    patterns = []
    def climb(left, path):
        if left == 0:
            patterns.append("+".join(map(str, path)))
            return
        if left >= 1:
            climb(left - 1, path + [1])
        if left >= 2:
            climb(left - 2, path + [2])
    climb(n, [])
    print("Total Ways:", len(patterns))
    print("Patterns:")
    print("\\n".join(patterns))


"""Filter Characters from a String: Remove every character from the target string that appears in the reference string."""
def q46():
    target = input("Enter target string: ")
    reference = set(input("Enter reference string: "))
    print("".join(c for c in target if c not in reference))


"""Sum of Odd Numbers in a List: Calculate the sum of all odd numbers in a list. The assignment asks for regular parameters, list comprehension, and a user-defined function approaches."""
def q47():
    nums = list(map(int, input("Enter numbers: ").split()))
    print(sum(x for x in nums if x % 2 != 0))


"""Palindrome Number Using a Decorator: Use a decorator function to check whether a non-negative integer is a palindrome."""
def q48():
    def check_palindrome(function):
        def wrapper(num):
            result = function(num)
            print(num, "is a Palindrome" if result else "is Not a Palindrome")
        return wrapper
    @check_palindrome
    def is_palindrome(num):
        return str(num) == str(num)[::-1]
    is_palindrome(int(input("Enter number: ")))


"""Cumulative Average Using a Closure: Use a closure that stores entered numbers and displays the cumulative average after each new number."""
def q49():
    def make_average():
        values = []
        def add(number):
            values.append(number)
            return sum(values) / len(values)
        return add
    average = make_average()
    n = int(input("How many numbers? "))
    for _ in range(n):
        print("Cumulative Average:", average(int(input("Enter number: "))))


"""Remove Elements Greater Than 20 Using Decorator and Filter: Use a decorator and Python's filter() function to retain only list elements less than or equal to 20."""
def q50():
    def decorator(function):
        def wrapper(nums):
            return function(nums)
        return wrapper
    @decorator
    def remove_large(nums):
        return list(filter(lambda x: x <= 20, nums))
    nums = list(map(int, input("Enter numbers: ").split()))
    print(remove_large(nums))


"""File and Directory Management Using os and time: Create nested directories and a file, display directory information, calculate file sizes, retrieve timestamps, and list directory contents."""
def q51():
    import os
    import time
    folder = os.path.join("My_Project", "assignments", "task1")
    os.makedirs(folder, exist_ok=True)
    print(os.getcwd())
    print(os.getcwdb())
    filename = os.path.join(folder, "sample.py")
    with open(filename, "w") as file:
        file.write("print('Python Assignment')")
    print(os.path.isdir(folder))
    total = 0
    for root, dirs, files in os.walk("My_Project"):
        for name in files:
            total += os.path.getsize(os.path.join(root, name))
    print("Total size:", total, "bytes")
    print("Access time:", time.ctime(os.path.getatime(filename)))
    print("Modified time:", time.ctime(os.path.getmtime(filename)))
    print("Directory contents:", os.listdir(folder))


"""CSV Data Cleaning and JSON Conversion: Read employee records from CSV data, trim whitespace, skip invalid or missing values, convert data types, and write valid records to a JSON file."""
def q52():
    import csv
    import json
    from io import StringIO
    raw_data = """Name,Age,Salary,Join Date
Alice, 30, 95000, 2015-03-01
Bob, , 60000, 2018-07-15
Charlie, 35, Unknown, 2024-02-01
Diana, 40, 110000, 2021-11-03"""
    cleaned_records = []
    reader = csv.DictReader(StringIO(raw_data))
    for row in reader:
        try:
            name = row["Name"].strip()
            age = int(row["Age"].strip())
            salary = float(row["Salary"].strip())
            join_date = row["Join Date"].strip()
            if not name or not join_date:
                continue
            cleaned_records.append({"name": name, "age": age, "salary": salary, "join_date": join_date})
        except ValueError:
            continue
    with open("cleaned_data.json", "w") as file:
        json.dump(cleaned_records, file, indent=2)
    print(cleaned_records)


"""Longest Substring Without Repeating Characters: Use a sliding window and a Boolean visited array to find the length of the longest substring without repeated lowercase letters."""
def q53():
    s = input("Enter lowercase string: ")
    visited = [False] * 26
    left = best = 0
    for right, ch in enumerate(s):
        index = ord(ch) - 97
        while visited[index]:
            visited[ord(s[left]) - 97] = False
            left += 1
        visited[index] = True
        best = max(best, right - left + 1)
    print("Length of the longest unique substring:", best)


"""Generator Function to Extract Vowels: Create a generator named getvowels() that yields only the vowels found in a person's name."""
def q54():
    def getvowels(name):
        for ch in name:
            if ch in "aeiouAEIOU":
                yield ch
    name = input("Enter name: ")
    for vowel in getvowels(name):
        print(vowel)


"""User-Defined Iterator for Decimal Values: Create a NumberIterator class using __iter__() and __next__() to generate values from 0.0 to 1.0 in increments of 0.25."""
def q55():
    class NumberIterator:
        def __init__(self, start, stop, step):
            self.current = start
            self.stop = stop
            self.step = step
        def __iter__(self):
            return self
        def __next__(self):
            if self.current > self.stop:
                raise StopIteration
            value = round(self.current, 10)
            self.current += self.step
            return value
    for value in NumberIterator(0.0, 1.0, 0.25):
        print(value)


"""Move All Zeros to the End Using List Comprehension: Move zeros to the end of a list while preserving the order of all non-zero elements."""
def q56():
    values = list(map(int, input("Enter numbers: ").split()))
    result = [x for x in values if x != 0] + [x for x in values if x == 0]
    print(result)


"""Student Performance Analyzer: Use standard-library modules to calculate student averages, find the highest average, select a random student, display the date, classify grades with Counter, and calculate total marks with reduce()."""
def q57():
    from collections import Counter
    from functools import reduce
    from datetime import date
    import random
    students = {"Tarun": [82, 91, 78], "Karthik": [65, 72, 68], "Chadrika": [91, 95, 89], "Trisha": [76, 81, 79], "Atul": [88, 84, 92]}
    averages = {name: sum(marks) / len(marks) for name, marks in students.items()}
    print("Averages:", averages)
    print("Highest Average:", max(averages, key=averages.get))
    print("Random Student:", random.choice(list(students)))
    print("Date:", date.today())
    grades = Counter("A" if avg >= 85 else "B" if avg >= 70 else "C" for avg in averages.values())
    print("Grades:", grades)
    total = reduce(lambda a, b: a + b, (mark for marks in students.values() for mark in marks))
    print("Total Marks:", total)


"""Automated Course Project Team Allocation: Group students by department, generate possible teams, randomly select a team of the requested size, calculate total and average marks, and display the allocation date. The original assignment specifies accepting team size from the command line."""
def q58():
    from collections import defaultdict
    from itertools import combinations
    from functools import reduce
    from datetime import date
    import random
    import math
    import sys
    students = [("Anita", "CSE", 85), ("Rahul", "CSE", 78), ("Priya", "CSE", 92), ("Kiran", "CSE", 80),
                ("Asha", "AI", 88), ("Ravi", "AI", 75), ("Meena", "AI", 90), ("John", "AI", 82),
                ("Neha", "Data Science", 91), ("Arun", "Data Science", 79), ("Sara", "Data Science", 86), ("Vikram", "Cyber Security", 83)]
    size = int(input("Enter team size: ")) if len(sys.argv) == 1 else int(sys.argv[1])
    groups = defaultdict(list)
    for student in students:
        groups[student[1]].append(student)
    department = input("Enter department: ")
    possible = list(combinations(groups[department], size))
    if not possible:
        print("No team available")
        return
    team = random.choice(possible)
    total = reduce(lambda a, b: a + b, [x[2] for x in team])
    print("Team Size:", size)
    print("Allocation Date:", date.today())
    print("Department:", department)
    for name, dep, marks in team:
        print(name, marks)
    print("Total Marks:", total)
    print("Average Marks:", total / size)


"""Student Marks Management System: Accept multiple student names and marks, validate inputs using assert and exceptions, raise InvalidMarksError for marks outside 0–100, and save valid records to student_records.txt."""
def q59():
    class InvalidMarksError(Exception):
        pass
    while True:
        try:
            name = input("Enter student name: ")
            assert name.strip(), "Name cannot be empty"
            marks = float(input("Enter marks: "))
            if not 0 <= marks <= 100:
                raise InvalidMarksError("Marks must be between 0 and 100")
            with open("student_records.txt", "a") as file:
                file.write(name + "," + str(marks) + "\\n")
            print("Record saved")
        except (ValueError, AssertionError, InvalidMarksError) as error:
            print("Error:", error)
        finally:
            print("Record processing completed")
        if input("Add another? yes/no: ").lower() != "yes":
            break


"""Insert a Sensor Reading into a NumPy Array: Accept an insertion position and integer value, validate the value using isdigit(), handle invalid values and positions with exceptions, and display the updated array."""
def q60():
    import numpy as np
    values = np.array([10, 20, 30, 40, 50])
    print("Original:", values)
    try:
        position = int(input("Enter insertion position: "))
        element = input("Enter integer value: ")
        if not element.isdigit():
            raise ValueError("Only integer digits are allowed")
        if position < 0 or position > len(values):
            raise IndexError("Invalid position")
        values = np.insert(values, position, int(element))
        print("Updated:", values)
    except (ValueError, IndexError) as error:
        print("Error:", error)
    finally:
        print("Insertion process completed")


"""Precious Metal Loan Management: Define calculate_interest(metal, purity, amount, tenure), determine the rate for supported metal purities, calculate interest, and handle missing arguments and invalid values with exceptions."""
def q61():
    def calculate_interest(metal=None, purity=None, amount=None, tenure=None):
        if None in (metal, purity, amount, tenure):
            raise TypeError("All four arguments are required")
        rates = {"gold": {18: 0.12, 22: 0.10, 24: 0.08},
                 "silver": {925: 0.11, 950: 0.10, 999: 0.09},
                 "platinum": {900: 0.10, 950: 0.09, 999: 0.08}}
        metal = metal.lower()
        if metal not in rates or purity not in rates[metal]:
            raise ValueError("Invalid metal or purity")
        return amount * rates[metal][purity] * tenure / 100
    try:
        metal = input("Metal: ")
        purity = int(input("Purity: "))
        amount = float(input("Loan amount: "))
        tenure = int(input("Tenure in years: "))
        print("Interest:", calculate_interest(metal, purity, amount, tenure))
    except (TypeError, ValueError) as error:
        print("Error:", error)
    else:
        print("Calculation completed")
    finally:
        print("Loan processing finished")


"""Rat in a Maze Using Backtracking: Find a path from the top-left to bottom-right of a binary maze using four-direction movement, backtracking, and a solution-path matrix."""
def q62():
    maze = eval(input("Enter maze: "))
    n = len(maze)
    path = [[0] * n for _ in range(n)]
    visited = [[False] * n for _ in range(n)]
    def solve(r, c):
        if r < 0 or c < 0 or r >= n or c >= n or maze[r][c] == 0 or visited[r][c]:
            return False
        visited[r][c] = True
        path[r][c] = 1
        if r == n - 1 and c == n - 1:
            return True
        for dr, dc in ((1,0), (0,1), (-1,0), (0,-1)):
            if solve(r + dr, c + dc):
                return True
        path[r][c] = 0
        visited[r][c] = False
        return False
    if maze[0][0] and maze[n - 1][n - 1] and solve(0, 0):
        print("Solution Path:")
        for row in path:
            print("".join(map(str, row)))
    else:
        print("No solution exists")


"""Debugging a Coin-Toss Game: Create a coin-toss prediction program that demonstrates runtime debugging by inspecting the guess, toss, result, and their types."""
def q63():
    import random
    guess = input("Predict heads or tails: ").lower()
    toss = random.choice(["heads", "tails"])
    result = "Correct" if guess == toss else "Incorrect"
    print("Toss:", toss)
    print("Result:", result)


"""Printer Class and Objects: Create a Printer class and three printer objects containing print capacity, color or monochrome mode, and printer type. Display their object identities."""
def q64():
    class Printer:
        def __init__(self, capacity, mode, printer_type):
            self.capacity = capacity
            self.mode = mode
            self.printer_type = printer_type
    printer1 = Printer(20, "Color", "Inkjet")
    printer2 = Printer(30, "Mono", "Laser")
    printer3 = Printer(15, "Color", "Laser")
    for printer in (printer1, printer2, printer3):
        print(printer.capacity, printer.mode, printer.printer_type, id(printer))


"""MovieTicket Class: Create a MovieTicket class with a constructor accepting movie_name, theatre, and seat_number, then create three ticket objects."""
def q65():
    class MovieTicket:
        def __init__(self, movie_name, theatre, seat_number):
            self.movie_name = movie_name
            self.theatre = theatre
            self.seat_number = seat_number
    ticket1 = MovieTicket("Avatar", "PVR", "A1")
    ticket2 = MovieTicket("Leo", "INOX", "B2")
    ticket3 = MovieTicket("Jawan", "Cinepolis", "C3")
    for ticket in (ticket1, ticket2, ticket3):
        print(ticket.movie_name, ticket.theatre, ticket.seat_number)


programs = {i: globals()["q" + str(i)] for i in range(1, 66)}

if __name__ == "__main__":
    number = int(input("Enter question number (1-65): "))
    if number in programs:
        programs[number]()
    else:
        print("Invalid question number")

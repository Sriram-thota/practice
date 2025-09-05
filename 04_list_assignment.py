# LIST DATATYPE ASSIGNMENT - 50 QUESTIONS
# ======================================

# SOLVED EXAMPLE
# --------------
# Question: Find the maximum and minimum values in a list
print("SOLVED EXAMPLE:")
print("Find the maximum and minimum values in a list")
numbers = [23, 45, 12, 67, 34, 89, 56]
max_val = max(numbers)
min_val = min(numbers)
print(f"List: {numbers}")
print(f"Maximum: {max_val}")
print(f"Minimum: {min_val}")
print("-" * 50)

# Question 1
print("Question 1: Create a list of first 10 square numbers")
squares = [x**2 for x in range(1, 11)]
print(squares)

# Question 2
print("\nQuestion 2: Find the sum of all even numbers in [1,2,3,4,5,6,7,8,9,10]")
nums = list(range(1, 11))
even_sum = sum([x for x in nums if x % 2 == 0])
print(even_sum)

# Question 3
print("\nQuestion 3: Remove duplicates from [1,2,2,3,4,4,5,6,6,7]")
lst = [1,2,2,3,4,4,5,6,6,7]
unique = list(set(lst))
print(unique)

# Question 4
print("\nQuestion 4: Sort list [64,34,25,12,22,11,90] in descending order")
arr = [64,34,25,12,22,11,90]
arr.sort(reverse=True)
print(arr)

# Question 5
print("\nQuestion 5: Find average of [15,23,31,42,56,78,91]")
nums = [15,23,31,42,56,78,91]
avg = sum(nums)/len(nums)
print(avg)

# Question 6
print("\nQuestion 6: Create a list of first 15 Fibonacci numbers")
fib = [0,1]
for i in range(2,15):
    fib.append(fib[-1]+fib[-2])
print(fib)

# Question 7
print("\nQuestion 7: Find second largest number in [45,67,23,89,12,34,78]")
lst = [45,67,23,89,12,34,78]
lst_sorted = sorted(lst, reverse=True)
print(lst_sorted[1])

# Question 8
print("\nQuestion 8: Reverse [1,2,3,4,5,6,7,8,9,10]")
nums = list(range(1,11))
nums.reverse()
print(nums)

# Question 9
print("\nQuestion 9: Count how many times 5 appears")
lst = [1,5,2,5,3,5,4,5,6]
print(lst.count(5))

# Question 10
print("\nQuestion 10: Prime numbers between 1 and 50")
primes = []
for n in range(2,51):
    if all(n % i != 0 for i in range(2,int(n**0.5)+1)):
        primes.append(n)
print(primes)

# Question 11
print("\nQuestion 11: Flatten nested list [[1,2,3],[4,5,6],[7,8,9]]")


# Question 12
print("\nQuestion 12: Common elements between [1,2,3,4,5] and [4,5,6,7,8]")
a = [1,2,3,4,5]
b = [4,5,6,7,8]
print(list(set(a)&set(b)))

# Question 13
print("\nQuestion 13: Create list of lists [[1,2],[3,4],[5,6]]")
lol = [[1,2],[3,4],[5,6]]
print(lol)

# Question 14
print("\nQuestion 14: Sum of each sublist [[1,2,3],[4,5,6],[7,8,9]]")
matrix = [[1,2,3],[4,5,6],[7,8,9]]
print([sum(row) for row in matrix])

# Question 15
print("\nQuestion 15: Transpose matrix [[1,2,3],[4,5,6],[7,8,9]]")


# Question 16
print("\nQuestion 16: Max in each sublist [[1,5,3],[9,2,7],[4,8,6]]")
matrix = [[1,5,3],[9,2,7],[4,8,6]]
print([max(row) for row in matrix])

# Question 17
print("\nQuestion 17: Create a 3D list [[[1,2],[3,4]],[[5,6],[7,8]]]")
threeD = [[[1,2],[3,4]],[[5,6],[7,8]]]
print(threeD)

# Question 18
print("\nQuestion 18: Sum of all elements in 3D list")
total = sum(sum(sum(inner) for inner in outer) for outer in threeD)
print(total)

# Question 19
print("\nQuestion 19: Extract even numbers from [[1,2,3],[4,5,6],[7,8,9]]")
nested = [[1,2,3],[4,5,6],[7,8,9]]
evens = [x for sub in nested for x in sub if x%2==0]
print(evens)

# Question 20
print("\nQuestion 20: Mixed list")
mixed = [1,"hello",3.14,True,[1,2,3]]
print(mixed)

# Question 21
print("\nQuestion 21: Length of strings ['apple','banana','cherry','date']")
words = ["apple","banana","cherry","date"]
print([len(w) for w in words])

# Question 22
print("\nQuestion 22: Create list of tuples")
tup_list = [(1,'a'),(2,'b'),(3,'c')]
print(tup_list)

# Question 23
print("\nQuestion 23: Extract first element from each tuple")
print([t[0] for t in tup_list])

# Question 24
print("\nQuestion 24: Create list of dictionaries")
people = [{'name':'Alice','age':25},{'name':'Bob','age':30}]
print(people)

# Question 25
print("\nQuestion 25: Extract all 'name' values")
print([p['name'] for p in people])

# Question 26
print("\nQuestion 26: Person with max age")
oldest = max(people, key=lambda x: x['age'])
print(oldest)

# Question 27
print("\nQuestion 27: Create 4D list")
fourD = [[[[1,2],[3,4]],[[5,6],[7,8]]],[[[9,10],[11,12]],[[13,14],[15,16]]]]
print(fourD)

# Question 28
print("\nQuestion 28: Max in 4D list")


# Question 29
print("\nQuestion 29: Create list of sets")
sets = [{1,2,3},{4,5,6},{7,8,9}]
print(sets)

# Question 30
print("\nQuestion 30: Union of all sets")
print(set().union(*sets))

# Question 31
print("\nQuestion 31: List of complex numbers")
comp = [1+2j,3+4j,5+6j]
print(comp)

# Question 32
print("\nQuestion 32: Magnitude of each complex number")
print([abs(c) for c in comp])

# Question 33
print("\nQuestion 33: Nested list [1,[2,3],[4,[5,6]],7]")
nested = [1,[2,3],[4,[5,6]],7]
print(nested)

# Question 34
print("\nQuestion 34: Count depth of nesting")


# Question 35
print("\nQuestion 35: List of functions [len,str,int,float]")
funcs = [len,str,int,float]
print(funcs)

# Question 36
print("\nQuestion 36: Apply each function to '123'")
for f in funcs:
    try:
        print(f("123"))
    except:
        print("Error")

# Question 37
print("\nQuestion 37: List of lambdas")

# Question 38
print("\nQuestion 38: Apply each lambda to 5")


# Question 39
print("\nQuestion 39: List of classes [list,dict,set,tuple]")
cls = [list,dict,set,tuple]
print(cls)

# Question 40
print("\nQuestion 40: Instances of each class")


# Question 41
print("\nQuestion 41: List of None values")
none_list = [None,None,None,None]
print(none_list)

# Question 42
print("\nQuestion 42: Replace None with 0")
none_list = [0 if v is None else v for v in none_list]
print(none_list)

# Question 43
print("\nQuestion 43: List of booleans")
bools = [True,False,True,False]
print(bools)

# Question 44
print("\nQuestion 44: Count True values")
print(bools.count(True))

# Question 45
print("\nQuestion 45: List of ranges [range(3),range(5),range(2)]")
ranges = [range(3),range(5),range(2)]
print(ranges)

# Question 46
print("\nQuestion 46: Convert each range to list")
print([list(r) for r in ranges])

# Question 47
print("\nQuestion 47: List of generators")
gens = [(x for x in range(3)),(x for x in range(5))]
print(gens)

# Question 48
print("\nQuestion 48: Convert each generator to list")
print([list(g) for g in gens])

# Question 49
print("\nQuestion 49: List of iterators [iter([1,2,3]), iter([4,5,6])]")
iters = [iter([1,2,3]),iter([4,5,6])]
print(iters)

# Question 50
print("\nQuestion 50: Extract all elements from each iterator")
print([list(i) for i in iters])

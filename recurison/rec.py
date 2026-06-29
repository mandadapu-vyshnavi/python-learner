'''

def is a keyword 
function is a block of reuseable code 
parameters means input 
function_name ---> identifier


def function  name(parameters):
       """Docstring"""
       statements 
       return statement 

example:
def hello():
    print("Hello")
#calling the function 
hello()

#sum of two numbers 
def add(a,b) #a,b are parameters 
    return a+b

#Types of arguments 
1.positional arguments 
sum of two numbers 
def add(a,b) #a,b are parameters 
    return a+b
#call 
add(2,3) #arguments 

2.keyword arguments 
sum of two numbers 
def add(a,b) #a,b are parameters 
    return a+b
#call 
add(b=2,a=3) #arguments 

3.default parametets/arguments 
def greet(name='manish')
    print(f"Hello {name})      #we are passing before only so it is called as default 

4.variable len arguments 
def total(*a)
    print(a)

5.keyword var len arguments 
def total(**b):
    print(b)


#lambda function : anonymous 
-->name less function 
lambda a,b:a+b
add()

#map():aapplies the function each 
map(function,iterable)

#filter 
selects the elements based up on the condition 
syntax: 
filter(function,iterable)

#reduce
repeatedly applies function 
reduces the iterable 
'''
'''
recurtion is a programing technique where a function call itself to solve smaller versions of the same problem 

function --> calls itself --> again --> again 

1.base case 
condition where the recursion stops 

2.recursive case:
function calls itself with a smaller input 
'''
def hello(n):
    if n==0:  #base condition 
        return
    print("Hello")
    #recursive call
    hello(n-1)

hello(5)

#hello(5) 
# hello 
# hello(4)
# hello 
# hello(3)
# hello
# hello(2)
# hello
# hello(1)
# hello
# hello(0)
# hello 
'''
call stack: LIFO(Last in first out) #stack principle 
stores function calls in memory 
 
Every function call: 
gets added to stack 
removed after the completion 

def fun1()
    print("Fun1")
    fun2()

def fun2()
    print("func2)

fun1()

main 
 func2 

'''
def count(n):
    if n==0:
        return 
    print("Before:",n)
    count(n-1)
    print("after:",n)  

#added in stack and remove from stack if work is 
'''  0        count(0) #base condition 
     1  |     count(1)|#pop after:1
     2  |    count(2) |#pop after:2
     3  |   count(3)  |#pop after:3
     4  |      |
     5  |  count(5)  |#pop after:4
         
     
 
code Before recursive call:
-->executes while going dowm 
code after recursive call
-->Executes while returing 

'''
'''
problem:3
reverse a string 

problem:4
given with n=1234
perform the sum of all the digits 
1234 = 1+2+3+4=10

problem:5 
check palindrome string using recursion 
input:madam 
output:true
'''
def palindrome(s):
    if len(s) <= 1:
        return True

    if s[0] != s[-1]:
        return False

    return palindrome(s[1:-1])

s = input()

print(palindrome(s))
 
 #stack unwinding starts 

#is_palindrome ("a") = True
#is_palindrome()
#is_palindrome()

'''
problem:6
print the numbers from N to 1
N = 5 
5 4 3 2 1
'''
def print_numbers(n):
    if n == 0:
        return

    print(n, end=" ")
    print_numbers(n - 1)

n = int(input("Enter the number"))

print_numbers(n)

'''
problem-07
find the largrst element in an array using recurison 
input:[3,9,2,15,7]
outtput:15
main idea:
compare current element with max of remaining array 
arr = [3,9,2,15,7]
       0 1 2 3 4
call    n   arr[n-1]    what it does             return 
 1      5     arr[]
 2      4
 3      3
 4      2
 5      1
'''

def find_max(arr,n):
    if n == 1:
        return arr[0]

    return max(arr[n - 1], find_max(arr, n - 1))

arr = [3, 9, 2, 15, 7]

print(find_max(arr, len(arr)))

'''
problem:8
check array is sorted or not using recursion 
input:[1,2,3,4,5]
output:True
'''
def is_sorted(arr, index=0):
    if index == len(arr) - 1:
        return True

    if arr[index] > arr[index + 1]:
        return False

    return is_sorted(arr, index + 1)

arr = [1, 2, 3, 4, 5]

print(is_sorted(arr)) 

'''
arr = [1,2,3,4,5]
call-1
is_sorted(arr,0)

1>2
 False 

 is_sorted




'''
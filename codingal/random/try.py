numbers1 = [1, 2, 3]
numbers2 = [4, 5, 6]
result = map(lambda x, y : x + y, numbers1, numbers2)
print(numbers1)
print(numbers2)
print('The sum of the 2 lists is')
print(list(result))

nums = [1, 2, 3, 4, 5]
print('the list is', nums)

def sq(n):
    return n*n
squares = list(map(sq, nums))
print('the squares of numbers in the list is: ')
print(squares)

#use zip to make dict
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print('the list is: ', numbers)

enum = [x for x in numbers if x%2==0]
print("the list of multiples of 2 from the list is:", enum)

thirdnum = [y for y in numbers if y%3==0]
print("the list of multiples of 3 from the list is:", thirdnum)

fournum = [z for z in numbers if z%4==0]
print("the list of multiples of 4 from the list is:", fournum)

fivenum = [w for w in numbers if w%5==0]
print("the list of multiples of 4 from the list is:", fivenum)
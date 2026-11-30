test_dict = {'aeshaan' : 2, 'is' : 1, 'best' : 3, 'at' : 2, 'Coding games' : 6}
  
print("The original dictionary : " +  str(test_dict))
  
x = 2
  
repeat = 0
for key in test_dict:
    if test_dict[key] == x:
        repeat = repeat + 1

print("Frequency of K is : " + str(repeat))


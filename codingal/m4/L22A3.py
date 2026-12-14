import array as arr

array = arr.array('i', [1, 3, 5, 3, 7, 9, 3])

print('the original array is: '+str(array))
print('the number of occurence in the said array of 3 is: ', str(array.count(3)))
print('the array backwards is: ' +str(array[::-1]))
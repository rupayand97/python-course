num = [45, 32, 65, 76, 23]
print(num)      # o/p: [45, 32, 65, 76, 23]
print(num[0])   # o/p: 45

print(num[2:])  # o/p: [65, 76, 23]
print(num[:2])  # o/p: [45, 32]

print(num[-1])      # o/p: 23
print(num[-3:-1])   # o/p: [65, 76]
print(num[:-1])     # o/p: [45, 32, 65, 76]

names = ['naveen', 'kiran', 'john']
print(names)

value = [7.18, 'Raj', 25]
print(value)        # o/p: [7.18, 'Raj', 25]   //can store different kinds of data

mil = [num, names]
print(mil)  # o/p: [[45, 32, 65, 76, 23], ['naveen', 'kiran', 'john']]  //two list inside a list
 
#list is mutable in nature
num.append(12)
print(num)      # o/p: [45, 32, 65, 76, 23, 12]  // 12 is appended at last

num.insert(3, 44)
print(num)      # o/p: [45, 32, 65, 44, 76, 23, 12]   // added in a particular index(here in index 3 added 44)

num.remove(44)
print(num)   # o/p: [45, 32, 65, 76, 23, 12] // element 44 is deleted from the list

num.pop()
print(num)   # o/p: [45, 32, 65, 76, 23]    //last element is poped out

num.pop(1)
print(num)   # o/p: [45, 65, 76, 23]    // poped out the element of index 1

del num[2:] # delete a range of value
print(num)  # o/p: [45, 65]  //from 2 to last are deleted
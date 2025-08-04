import random
import time
# Implementation of Binary Search Algorithm !!
# we will prove that binary search is faster then naive search
# naive search : Scan entire list and ask if its equal to target
# if yes, return index
# else return -1

#Generate 10 random numbers between 10 and 30

def naive_search(l, target):
    for i in range(len(l)):
        if l[i] == target:
            return i
    return -1

# Binary Search is used divide and conquer!
# we will leverage that Fact that our list is SORTED

def binary_search(l, target, low= None,high=None ):
    if low == None:
        low = 0

    if high == None:
        high = (len(l)) - 1

    if high < low:
        return -1

    midpoint = (low + high) // 2

    if l[midpoint] == target:
        return midpoint

    elif target < l[midpoint]:
        return binary_search(l, target, low, midpoint - 1)

    else:
        # if target > l[midpoint]
        return binary_search(l,target, midpoint + 1, high)

if __name__ == '__main__':
    # case - 1
    # list = [i for i in range(1, 101)]
    # print(list)
    # print(naive_search(list, 69))
    # print(binary_search(list,69))



    # case - 2
    length  = 10000
    sorted_list = set()
    while len(sorted_list)< length:
        sorted_list.add(random.randint(-5*length, 5*length))
    sorted_list = sorted(list(sorted_list))

    start = time.time()
    for target in sorted_list:
        naive_search(sorted_list,target)
    end = time.time()
    naive_search_time = (end - start)/length
    print("Naive Search time :",naive_search_time , "seconds")

    start = time.time()
    for target in sorted_list:
        binary_search(sorted_list, target)
    end = time.time()
    binary_search_time = (end - start) / length
    print("Binary Search time :", binary_search_time, "seconds")


    if binary_search_time > naive_search_time:
        print('binary_search_time is faster')

    elif naive_search_time > binary_search_time:
        print('naive_search_time is faster')

    else:
        print('both are work on same speed')






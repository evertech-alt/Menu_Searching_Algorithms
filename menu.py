import time

# Linear search
def linear_search(arr, key):
    for i in range(len(arr)):
        if arr[i] == key:
            return i
    return -1

# Binary search
def binary_search(arr, key):
    sorted_arr = sorted(arr)
    left = 0
    right = len(sorted_arr) - 1

    while left <= right:
        mid = (left + right)//2

        if sorted_arr[mid] == key:
            return mid
        elif sorted_arr[mid] < key:
            left = mid + 1
        else:
            right = mid - 1

    return -1

# Hashing
hash_table = {}

def insert_hash(arr):
    hash_table.clear()
    for i in range(len(arr)):
        hash_table[arr[i]] = i

def hash_search(key):
    return hash_table.get(key, -1)

# Main
arr = list(map(int, input("Enter elements : ").split()))
insert_hash(arr)

while True:
    print("\n1.Linear search algorithm")
    print("2.Binary search algorithm")
    print("3.Hashing algorithm")
    print("4.Compare all algorithms")  
    print("5.Exit")                   

    choice = int(input("Enter choice: "))

    if choice == 5:
        break

    key = int(input("Enter key(data) to search: "))

    # Linear
    if choice == 1:
        start = time.time()
        result = linear_search(arr,key)
        end = time.time()

        time_ms = (end - start)* 1000

        if result != -1:
            print(f"Element {key} found at index {result} ")
        else:
            print(f"Element {key} not found")

        print("Time: ",time_ms," milliseconds")

    # Binary
    elif choice == 2:
        start = time.time()
        result = binary_search(arr,key)
        end = time.time()

        time_ms = (end - start)* 1000

        if result != -1:
            print(f"Element {key} found at index {result} ")
        else:
            print(f"Element {key} not found")

        print("Time: ",time_ms," milliseconds")

    # Hashing
    elif choice == 3:
        start = time.time()
        result = hash_search(key)
        end = time.time()

        time_ms = (end - start) * 1000

        if result != -1:
            print(f"Element {key} found at index {result} ")
        else:
            print(f"Element {key} not found")

        print("Time: ",time_ms," milliseconds")

    #comparison
    elif choice == 4:
        start1 = time.time()
        linear_search(arr, key)
        end1 = time.time()

        start2 = time.time()
        binary_search(arr, key)
        end2 = time.time()

        start3 = time.time()
        hash_search(key)
        end3 = time.time()

        t1 = (end1 - start1) * 1000
        t2 = (end2 - start2) * 1000
        t3 = (end3 - start3) * 1000

        print("Total Linear Search time:", t1)
        print("Total Binary Search time:", t2)
        print("Total Hashing time:", t3)

        if t1 > t2 and t1 > t3:
            print("Linear Search is the slowest")
        elif t2 > t1 and t2 > t3:
            print("Binary Search is the slowest(Including sorting time)")
        else:
            print("Hashing is the slowest")

        if t1 < t2 and t1 < t3:
            print("Linear Search is the fastest")
        elif t2 < t1 and t2 < t3:
            print("Binary Search is the fastest(Including sorting time)")
        else:
            print("Hashing is the fastest")
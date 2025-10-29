def find_intersection(set1, set2):
    myIntersection = set1.intersection(set2)
    return myIntersection


set1 = set(map(int, input("Enter numbers for set-1 separated by spaces: ").split()))
set2 = set(map(int, input("Enter numbers for set-2 separated by spaces: ").split()))

result = find_intersection(set1, set2)
print("Intersection of set1 and sect2: ", result)
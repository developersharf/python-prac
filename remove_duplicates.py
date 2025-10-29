#write a program to remove duplicate item from a list


def remove_duplicates(user_list):
    unique_list = []
    for element in user_list:
        if element not in unique_list:
            unique_list.append(element)
    return unique_list
        


user_list = list(map(int, input("Enter numbers separated by spaces: ").split()))


result = remove_duplicates(user_list)
print(f"list after removing duplicates: {result}")

def check_empty_list(my_list):
    if len(my_list) == 0:
        return "This list is Empty"
    else:
        return "This list is not Empty"
    
    
user_list1 = []
print(check_empty_list(user_list1))    
    
user_list2 = [1, 2, 4]
print(check_empty_list(user_list2))    
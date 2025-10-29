#Write a program to flatten a nested list

def flatten_nested_list(nested_list):
    flattened_list = []
    for item in nested_list:
        if isinstance(item, list):
            flattened_list.extend(flatten_nested_list(item))
        else:
            flattened_list.append(item)
            
    return flattened_list
    
    
nested_list = [[22, 14, 16], ["Joe", "Sam", "Abel"], [True, False, True]]



flattened = flatten_nested_list(nested_list)
print("Flattened List: ", flattened)
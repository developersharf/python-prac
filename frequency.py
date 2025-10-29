
# def freq_checker(user_list):
  

user_list = list(map(int, input("enter the numbers list with space : ").split()))

unique_list = {}


for i in user_list:
    if i in unique_list:
        unique_list[i] += 1
    else:
        unique_list[i] = 1

for item, count in unique_list.items():
    print(f"Element {item} appeared {count} times")
# result = freq_checker(user_list)
# for 

# print(user_list)
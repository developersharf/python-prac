dicto = {"Name": "Sharf",
        "ID": 233067,
        "City": "Feni"
        }
print("Dictionary Before removal")
print(dicto)


key_rmv = input("Enter the Key you want to rmv: ")

if key_rmv in dicto:
    
    dicto[key_rmv].pop()
    
    print("Dictionary After removal")
    print(dicto)
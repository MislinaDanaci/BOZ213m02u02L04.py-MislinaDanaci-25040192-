str_1 = input("Enter the first string: ")
str_2 = input("Enter the second string: ")

list_1 = list(str_1.replace(" ", "").upper())
list_2 = list(str_2.replace(" ", "").upper())

list_1.sort()
list_2.sort()

str_1 = "".join(list_1)
str_2 = "".join(list_2)

if len(str_1) > 0 and str_1 == str_2:
    print("Anagram")
else:
    print("Anagram değil...")

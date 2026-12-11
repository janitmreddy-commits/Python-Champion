dict1 ={"name":"Jack","age":11,"favourt_sport":"Cricket"}
print(dict1["name"])
print(dict1.get("favourt_sport"))

dict1["age"] = 10
dict1["gender"] = "Male"
print(dict1)

dict1.pop("age")
print(dict1)

print(len(dict1))

for i in dict1:
    print(dict1[i])
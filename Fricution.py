test_dict = {"Codingal" : 7, "Is" : 4, "Best" : 8, "For" : 2, "Coding" : 5 }
print("The original dictionary : " + str(test_dict))
K = 2
res = 0
for key in test_dict:
    if test_dict[key] == K:
        res = res + 1
print("Frequency of K is : " + str(res))
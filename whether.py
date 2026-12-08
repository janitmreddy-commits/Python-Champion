weather = (1,0,1,0,1,0,1,0,1,0,1,0,1,0,1,0,1,0,1,0)
sunny = 0
raniy = 0
for i in range(len(weather)):
    if(weather[i]==0):
        raniy+=1
    else:
        sunny+=1
if(sunny>raniy):
    print("Good weather")
else:
    print("Bad weather")
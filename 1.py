
l=[]                             # print no's b/w 2000 and 3200 such that divisible by 7 but not a multiple of 5
for i in range (2000,3201):
    if(i%7==0 and i%5!=0):
        l.append(str(i));

print(','.join(l))               # convert all list string items to a single string separated by ','
    
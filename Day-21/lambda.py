d={'a':500,'b':750,'c':270,'d':145}
gst=dict(map(lambda i:(i[0],i[1]+i[1]*0.18),d.items()))  #here i is a tuple bcoz of the input which is taken as d.items()
print(gst)                                               #here we are using d.items() bcoz for dict we can not perform indexing
greater=dict(filter(lambda i:(i[1]>500),d.items()))
print(greater)


s={'s1':True,'s2':False,'s3':True,'s4':True,'s5':False}
booked=dict(filter(lambda i:(i[1]==True),s.items()))
unbooked=dict(filter(lambda i:(i[1]!=True),s.items()))
print(booked)
print(unbooked)



d={'laptop':100000,'keyboard':2000,'camera':10000,'mouse':1300}
print(dict(sorted(d.items()))) #here we are printing the dict in ascending order based on keys
print(dict(sorted(d.items(),reverse=True))) #descending order


print(dict(sorted(d.items(),key=lambda i:i[1]))) #here we are printing the dict in ascending order based on values.so for keys we are assigning the values directly
print(dict(sorted(d.items(),key=lambda i:i[1],reverse=True))) #descending order
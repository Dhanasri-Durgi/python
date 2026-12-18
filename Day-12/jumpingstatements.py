#break

'''for i in range(1,11):
    if i==5:
        break
    print(i,end=' ')'''


#continue


'''for i in range(1,11):
    if i==5:
        continue
    print(i,end=' ')'''


#pass
#it is used as a placeholder for future code. when the pass statement is executed nothing happens, but you avoid getting an error when empty code is not allowed.
for i in range(1,11):
    pass

for i in range(1,11):
    if i==5:
        pass
    else:
        print(i,end=' ')
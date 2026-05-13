student = [ ['박이썬', 30,90,85,70],['이패스',100,75,85,30] ]
for my in student :
    name = my[0]
    total = sum(my[1:])
    print(f'{name}  총점 : {total}점  평균 : { round(total/4,2)}') #평균을 72.5 으로 표시 
    print(f'{name}  총점 : {total}점  평균 : { total/4:10.2f}')  #평균을 72.50 으로 표시 
    print()
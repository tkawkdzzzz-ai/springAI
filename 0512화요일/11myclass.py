class Emp:
    number = 0 #멤버변수=전역변수
    name = ''  #멤버변수=전역변수

    def inputMenu(cls):
        cls.number = int(input('번호입력>>>'))
        cls.name = input('이름입력>>>')

    def displayMenu(cls):
        print()
        print('입력받은 번호 =', cls.number)
        print('입력받은 이름 =', cls.name)

# 클래스안의 함수구현(첫번째인자 무조건 1개가 있어야함cls) 기술, 호출할때 cls무시 
# 클래스안의 함수호출은 반드시 클래스이름으로 객체화  변수 = 데이터 비슷
# 클래스의 객체화는 변수오브젝트객체명object = 클래스이름()  
ob = Emp()
ob.inputMenu()
ob.displayMenu()
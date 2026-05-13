hap,gob,mok = 0,0,0
num1,num2 = 0,0

try:
    num1 = int(input("숫자 1 입력 :"))
    num2 = int(input("숫자 2 입력 :"))
    
    hap = num1 + num2
    gob = num1 * num2
    mok = num1 / num2 #나누는 숫자가 0일 경우 에러가 난다.
except Exception as ex:
    print(ex, '에러가 발생했습니다\n메인화면으로 이동하세요')

#출력다양성
print(f'{num1} + {num2} = {hap}')
print(f'{num1} * {num2} = {gob}')
print(f'{num1} / {num2} = {mok}')
print()
print('메인화면 공지사항')
print('마이페이지 로그인체크')

# 안전장치 try~except예외
# 서버연결에러
# 계산연산,입력에서만 에러가 아니라
# 파일처리에서 경로를 잘못지정,파일명 잘못기술
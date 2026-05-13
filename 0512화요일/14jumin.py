jumin = "970101-2614816"
# 문제해결1] 주변 쪼개서자릿수체크 len() 앞자릿수6 뒷자릿수7
# 문제해결2] 12월 04일 생일입니다.
# 문제해결3]  성별구별

gender = jumin[7]
print('gerder =',gender)
if gender == 1 or gender == 3 :
    print('당신의 성별은 남성입니다.')
elif gender== '2' or gender == '3':
    print('당신의 성별은 여자입니다.')
else :
    print('잘못된 입력')
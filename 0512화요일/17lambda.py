def mysu(x):
    cal = 3*x+2
    return cal


print('일반식', mysu(8))
mylam = lambda x: 3*x+2
print('람다식', mylam(8))
print('람다식', (lambda x: 3*x+2)(8))
print()


def myExpress(x):
    if x%2==0:
        return "짝수"
    else:
        return "홀수"
    
print('일반식', myExpress(7))
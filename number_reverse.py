def getNumber():
    Num = int(input("Enter Number = "))
    return Num

def makePositive(Num):
    if Num < 0:
        return -Num
    return Num

def reverseNumber(Num):

    rev = 0
    
    while Num > 0:
        lastDigit = Num % 10
        rev = rev * 10 + lastDigit
        Num = Num // 10
    
    return rev 

def main():
    Num = getNumber()
    Num = makePositive(Num)
    result = reverseNumber(Num)
    print("Result",result)
    
main()

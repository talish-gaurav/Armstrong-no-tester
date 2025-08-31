print('''ARMSTRONG NUMBER
            TESTER''')

number = int(input("Enter your number: "))

digits = len(str(number))

res = 0

temp = number
while temp > 0:
    digit = temp % 10
    res += digit ** digits
    temp//= 10

if number == res:
    print(number,"is an Armstrong number.")
else:
    print(number,"is not an Armstrong number.")
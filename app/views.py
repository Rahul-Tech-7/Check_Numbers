from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def inheritance(request):
    return render(request,'inheritance.html')

def CheckNumbers(request):
    return render(request,'CheckNumbers.html')


def evenorodd(request):
    result = None
    if request.method == 'POST':
        try:
            num = int(request.POST['nu'])
            if num % 2 == 0:
                result = f'{num} is Even'
            else:
                result = f'{num} is Odd'
        except Exception:
            result = "Please enter a valid number!"
    return render(request, 'evenorodd.html', {'result': result})


def factors(request):
    result = None
    if request.method == 'POST':
        try:
            num = int(request.POST['nu'])
            result = f'Factors of {num} = '
            for val in range(1, num + 1):
                if num % val == 0:
                    result += str(val) + ' '  
        except Exception:
            result = "Please enter a valid number!"
    return render(request, 'factors.html', {'result': result})


def reverse(request):
    result=None
    if request.method=='POST':
        try:
            rev=0
            num=int(request.POST['nu'])
            dup = num
            while num!=0:
                rem=num%10
                rev=rem+rev*10
                num //=10
            result = f'Reverse of {dup} = {rev}'
        except Exception:
            result = "Please enter a valid number!"
    return render(request,'reverse.html',{'result':result})

def palindrome(request):
    result=None
    if request.method=='POST':
        try:
            rev=0
            num=int(request.POST['nu'])
            dup = num
            while num!=0:
                rem=num%10
                rev=rem+rev*10
                num //=10
            if dup == rev:
                result = f'{dup} is Palindrome'
            else:
                result = f'{dup} is Not Palindrome'
        except Exception:
            result = "Please enter a valid number!"
    return render(request,'palindrome.html',{'result':result})


def armstrong(request):
    result=None
    if request.method=='POST':
        try:
            num=int(request.POST['nu'])
            power=len(str(num))
            dup = num
            sum=0
            while num!=0:
                rem=num%10
                sum+=rem**power
                num //= 10
            if sum == dup:
                result=f'{dup} is ArmStrong'
            else:
                result=f'{dup} is Not ArmStrong'
        except Exception:
            result = "Please enter a valid number!"
    return render(request,'armstrong.html',{'result':result})


def disarium(request):
    result=None
    if request.method=='POST':
        try:
            num=int(request.POST['nu'])
            power=len(str(num))
            dup = num
            sum=0
            while num!=0:
                rem=num%10
                sum+=rem**power
                num //= 10
                power -=1
            if sum == dup:
                result=f'{dup} is DisArium'
            else:
                result=f'{dup} is Not DisArium'
        except Exception:
            result = "Please enter a valid number!"
    return render (request,'disarium.html',{'result':result})


def prime(request):
    result=None
    if request.method=='POST':
        try:
            num=int(request.POST['nu'])
            if num>1:
                for val in range(2,int(num**0.5)+1):
                    if num%val==0:
                        result=f'{num} is Not Prime'
                        break
                else:
                    result=f'{num} is Prime'
            else:
                result=f'{num} is Not Prime'
        except Exception:
            result='Please enter a valid number!'
    return render (request,'prime.html',{'result':result})


def strong(request):
    result=None
    if request.method=='POST':
        try:
            num=int(request.POST['nu'])
            dup=num
            sum_fact=0
            while num!=0:
                rem = num%10
                fact = 1
                for val in range(1,rem+1):
                    fact*=val
                sum_fact+=fact
                num //=10
            if dup == sum_fact:
                result = f'{dup} is Strong'
            else:
                result = f'{dup} is Not Strong'
        except Exception:
            result='Please enter a valid number!'
    return render(request,'strong.html',{'result':result})


def perfect(request):
    result=None
    if request.method=='POST':
        try:
            num=int(request.POST['nu'])
            sum=0
            for val in range(1,num//2+1):
                if num%val==0:
                    sum+=val
            if sum == num:
                result =f'{num} is Perfect'
            else:
                result = f'{num} is Not Perfect'
        except Exception:
            result = 'Please enter a valid number!'
    return render (request,'perfect.html',{'result':result})

def neon(request):
    result=None
    if request.method=='POST':
        try:
            num=int(request.POST['nu'])
            sq = num ** 2
            sum = 0
            while sq!=0:
                rem = sq % 10
                sum +=rem
                sq //=10
            if sum == num:
                result = f'{num} is Neon'
            else:
                result=f'{num} is Not Neon'
        except Exception:
            result='Please enter a valid number!'
    return render(request,'neon.html',{'result':result})


def spy(request):
    result=None
    if request.method=='POST':
        try:
            num=int(request.POST['nu'])
            dup=num
            sum=0
            product=1
            while num!=0:
                rem = num%10
                sum +=rem
                product *=rem
                num //=10
            if sum == product:
                result = f'{dup} is Spy'
            else:
                result = f'{dup} is Not Spy'
        except Exception:
            result = 'Please enter a valid number!'
    return render (request,'spy.html',{'result':result})


def happy(request):
    result=None
    if request.method=='POST':
        try:
            num=int(request.POST['nu'])
            dup = num
            sum=0
            while num>9:
                sum = 0
                while num!=0:
                    rem = num%10
                    sum +=rem**2
                    num //=10
                num = sum
            else:
                if num == 1 or num == 7 :
                    result = f'{dup} is Happy'
                else:
                    result = f'{dup} is Not Happy'
        except Exception:
            result='Please enter a valid number!'
    return render(request,'happy.html',{'result':result})


def composite(request):
    result=None
    if request.method=='POST':
        try:
            num=int(request.POST['nu'])
            if num>1:
                for val in range(2,int(num**0.5)+1):
                    if num%val==0:
                        result=f'{num} is Composite'
                        break
                else:
                    result=f'{num} is Not Composite'
            else:
                result=f'{num} is Not Composite'
        except Exception:
            result='Please enter a valid number!'
    return render (request,'composite.html',{'result':result})


def binarytodecimal(request):
    result = None
    if request.method == 'POST':
        try:
            num = int(request.POST['nu'])
            dup = num
            decimal_value = 0
            place = 1   
            while num != 0:
                rem = num % 10
                decimal_value += rem * place
                place *= 2
                num //= 10
            result = f'{dup} in Decimal = {decimal_value}'
        except Exception:
            result = 'Please enter a valid number!'
    return render(request, 'binarytodecimal.html', {'result': result})


def decimaltobinary(request):
    result = None
    if request.method == 'POST':
        try:
            num = int(request.POST['nu'])
            dup = num
            bin = 0
            place = 1
            while num!=0:
                rem = num % 2
                bin += rem * place
                place *= 10
                num //= 2
            result = f'{dup} in Binary = {bin}'
        except Exception:
            result = 'Please enter a valid number!'
    return render(request,'decimaltobinary.html',{'result':result})


def evilorodious(request):
    result = None
    if request.method == 'POST':
        try:
            num = int(request.POST['nu'])
            binary = bin(num)[2:]  
            count_ones = binary.count('1')

            if count_ones % 2 == 0:
                result = f'{num} is an Evil Number (Binary: {binary})'
            else:
                result = f'{num} is an Odious Number (Binary: {binary})'

        except Exception:
            result = 'Please enter a valid number!'
    
    return render(request, 'evilorodious.html', {'result': result})


def palyprime(request):
    result = None
    if request.method == 'POST':
        try:
            num = int(request.POST['nu'])
            rev = int(str(num)[::-1])
            if num == rev and num > 1 and all(num % i != 0 for i in range(2, int(num**0.5)+1)):
                result = f'{num} is PalyPrime'
            else:
                result = f'{num} is Not PalyPrime'
        except:
            result = 'Please enter a valid number!'
    return render(request, 'palyprime.html', {'result': result})



def emirp(request):
    result = None
    if request.method == 'POST':
        try:
            num = int(request.POST['nu'])
            rev = int(str(num)[::-1])
            is_prime = lambda n: n > 1 and all(n % i != 0 for i in range(2, int(n**0.5) + 1))
            
            if is_prime(num) and is_prime(rev) and num != rev:
                result = f'{num} is Emirp'
            else:
                result = f'{num} is Not Emirp'
        except:
            result = 'Please enter a valid number!'
    return render(request, 'emirp.html', {'result': result})

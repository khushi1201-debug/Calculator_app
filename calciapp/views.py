from django.shortcuts import render

# Create your views here.
def additionpage(request):
    return render(request,'calci.html')

def addition(request):
    num1=request.GET["num1"]
    num2=request.GET["num2"]
    answer=int(num1)+int(num2)
    return render(request,"calci.html",{"num1":num1,"num2":num2,"answer":answer})

def subtraction(request):
    num1=request.GET["num1"]
    num2=request.GET["num2"]
    answer=int(num1)-int(num2)
    return render(request,"calci.html",{"num1":num1,"num2":num2,"answer":answer})

def multiplication(request):
    num1=request.GET["num1"]
    num2=request.GET["num2"]
    answer=int(num1)*int(num2)
    return render(request,"calci.html",{"num1":num1,"num2":num2,"answer":answer})

def division(request):
    num1=request.GET["num1"]
    num2=request.GET["num2"]
    answer=int(num1)/int(num2)
    return render(request,"calci.html",{"num1":num1,"num2":num2,"answer":answer})
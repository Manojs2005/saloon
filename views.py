from django.shortcuts import render
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout

# Create your views here.
def main_view(request):
    return render(request, 'main.html')
def about_view(request):
    return render(request, 'register.html')
def hair_view(request):
    return render(request, 'hair.html')
def facial_view(request):
    return render(request, 'facial.html')
def mp_view(request):
    return render(request, 'mp.html')
def ms_view(request):
    return render(request, 'ms.html')
def bs_view(request):
    return render(request, 'bs.html')
def bri_view(request):
    return render(request, 'bri.html')
def haircolor_view(request):
    return render(request, 'haircolor.html')



def register(request):
    print('form')
    if request.method == 'POST':
        name = request.POST['fullname']
        email = request.POST['email']
        username = request.POST['username']
        password = request.POST['password']
        print(name,username,email,password)

        User.objects.create_user(
            last_name = name,
            email = email,
            username = username,
            password = password
        )  
        print('success')
    return render(request,'register.html')

def login_view(request):     
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(
            request,
            username=username,
             password=password
                             )
        if user is None:
            print('invalid credential')
        else:
            print('login success')
            login(request,user)
    return render(request,'login.html')

    
def logout_view(request):
     logout(request)
     print('user loged out')
     return render(request,'main.html')
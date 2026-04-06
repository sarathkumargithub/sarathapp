from django.shortcuts import render, redirect
from  django.contrib.auth import authenticate, login, logout # we imported authenticate ,login and logout for security  purpose
from .models import user 
from django.views import View 
from django.contrib.auth.decorators import login_required

#from django.contrib.auth.mixins import LoginRequiredMixin



# Create your views here.
#@login_required(login_url='/')
def loginpage(request): # we have created one function for login function 
    if request.user.is_authenticated:# user was logind but user did  minimise the dashboad 
        return redirect('ui/')
    context={
                "error": "" #context we have given empty
            
            }
    if request.method == "POST":

        print(request.POST) # the user name we created by "python manage.py superuser"

        USER=authenticate(username=request.POST['username'],password=request.POST['password'])# authenticate for post method purpost this is commend
        print(USER)# here if the user name and password is currect return name will show else none will return  
        
        if USER is not None: # if the user is not none that means user is currect name will return else none will return 
            login(request, USER)# login is a inbuild method 
            return redirect('ui/') #all datas is currect we neet to change inside page
        else:#else  error content will show 

            context={
                "error": "invalid username or password"
            
            }
            return render(request,'login.html',context)# we need to render login page with context error


    return render(request,'login.html',context) 

@login_required(login_url='/')
def logoutuser(request):
    logout(request)# no need to mention USER  for example " login(request, USER) " logout no need to mension user automatic it will get user
    return redirect('/')#login page it will redirect


@login_required(login_url='/')
def signuppage(request):

    context={
        "error":""
    }

    if request.method == "POST":
      
      user_check = user.objects.filter(username=request.POST['username'])#we need to see  user is already there (or) not or filtering exists user
      if len(user_check) > 0:# if the user is empty it will show error 
          context={
              "error":"*user name already exists!"
          }
          return render(request,'signup.html',context) 
          
          
      else:
         new_user=user(username=request.POST['username'],first_name=request.POST
         ['first_name'],last_name=request.POST['last_name']
         ,email=request.POST['email'],age=request.POST['age'],role=request.POST['role'])

         new_user.set_password(request.POST['password'])# password we  have  to create set function it is safe way

         new_user.save()

         return redirect('/')#login page it will go 


    return render(request,'signup.html',context) 

@login_required(login_url='/')
def ui(request):
    return render(request,'ui.html')


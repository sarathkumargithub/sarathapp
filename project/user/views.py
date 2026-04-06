from django.shortcuts import render,redirect
from .forms import *
from .models  import *
from django.views import View
from django.contrib.auth.decorators import login_required



# Create your views here.

@login_required(login_url='/')
def user_add(request):
    context = {
        'user_form':user_Form()
        
    }

    if request.method == "POST":
        user_form=user_Form(request.POST)
        if  user_form.is_valid():
            user_form.save()
            return redirect('/user/user_ui')
            
        
    return render(request,'user.html',context)

@login_required(login_url='/')
def user_ui(request):
    context={
        
        'all_user':user.objects.all()
    }
    return render(request,'user_ui.html',context)
#deletes datas frome data base 

@login_required(login_url='/')
def deleteuser(request,id):
    selected_user=user.objects.get(id=id)
    selected_user.delete()
    return redirect('/user/user_ui')

@login_required(login_url='/')
def updateuser(request,id):

    selected_product=user.objects.get(id=id)
  
   # context = {
      #    'product_form ': product_Form(instance=selected_product)

    #} 
    context = {
        'user_form':user_Form(instance=selected_product)
    }
    if request.method == "POST":

        user_form=user_Form(request.POST,instance=selected_product)

        if  user_form.is_valid():

            user_form.save()

            return redirect('/user/user_ui')
   
    return render(request,'user.html',context)

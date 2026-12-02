from django.shortcuts import redirect, render

from .models import Pic
from .forms import PicForm
from django.shortcuts import get_object_or_404
from django.contrib.auth.decorators import login_required
from .forms import UserRegistrationForm
from django.contrib.auth import login

# Create your views here.
def pics(request):
    # return HttpResponse("Got it mannnnn!!")
    return render(request,'pics.html') 


def pic_list(request):
    pics=Pic.objects.all().order_by('-created_at')
    return render(request,'pic_list.html',{'pics':pics})

@login_required
def pic_create(request): 
   
    if request.method=='POST':
        form=PicForm(request.POST,request.FILES)
        if form.is_valid():
            pic=form.save(commit=False)
            pic.user=request.user
            pic.save()
            return redirect('pic_list')
    else:
        form=PicForm()
    return render(request,'pic_form.html',{'form':form})

@login_required
def pic_edit(request,pk):
    pic=get_object_or_404(Pic,pk=pk ,user=request.user)
    if request.method=='POST':
        form=PicForm(request.POST,request.FILES,instance=pic)
        if form.is_valid():
            pic=form.save()
            return redirect('pic_list')
    else:
        form=PicForm(instance=pic)
    return render(request,'pic_form.html',{'form':form})

@login_required
def pic_delete(request,pk):
    pic=get_object_or_404(Pic,pk=pk,user=request.user)
    if request.method=='POST':
        pic.delete()
        return redirect('pic_list')
    return render(request,'pic_delete.html',{'pic':pic})

def register(request):
    if request.method=='POST':
        form=UserRegistrationForm(request.POST)
        if form.is_valid():
            user=form.save()
            login(request,user)
            return redirect('pic_list')
    else:
        form=UserRegistrationForm()
    return render(request,'registration/register.html',{'form':form})
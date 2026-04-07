import os

from django.shortcuts import redirect, render
import qrcode
from django.http import HttpResponseForbidden
from django.core.exceptions import PermissionDenied
from jeremi_app.form import Create_user
from jeremi_app.models import  Utilisateur
from django.shortcuts import get_object_or_404
 
# Create your views here.
def user_view(request,pk):
    user =  get_object_or_404(Utilisateur,pk=pk)
    # if request.user.pk != user.pk and not request.user.is_staff:
    #     raise PermissionDenied 

    return render(request, 'user_view.html', {'user':user})


 
 
def control(request):
    form = Create_user()
    if request.method=='POST':
        form = Create_user(request.POST, request.FILES)
        if form.is_valid():
            user = form.save()

            lien = request.build_absolute_uri(f"/user_view/{user.pk}/user")

            qr= qrcode.make(lien)
            qr.save(f"media/code/codeqr_{user.pk}.png")
            user.codeqr = f"code/codeqr_{user.pk}.png"
           
            user.save()
            return redirect('manage')
    else:
        form = Create_user()
 
    return render(request, 'control.html', {'form':form})
    
 

 
def manage(request,):
    users = Utilisateur.objects.all()
 
    return render(request, 'manage.html', {'users':users})


 
def delete(request,pk):
    user = Utilisateur.objects.get(pk=pk)
    if request.method=='POST':
        user.delete()
        return redirect('manage')
    return render(request, 'delete.html', {'user':user})
 
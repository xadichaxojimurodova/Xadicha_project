from django.shortcuts import render
from .models import Phone
# Create your views here.

def list_phone(request):
    print('nima gap')
    tellar=Phone.objects.all()
    context={
        'phones':tellar
    }
    return render(request,'phone/list.html',context)
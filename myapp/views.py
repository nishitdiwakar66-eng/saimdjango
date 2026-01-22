from django.shortcuts import render,redirect
from .models import *
from django.http import HttpResponse

# Create your views here.
def index(request):
    if (request.method == 'POST'):
        subject = request.POST.get('subject')
        name= request.POST.get('name')
        email= request.POST.get('email')
        message=request.POST.get('message')

        enquiry= Enquiry(subject=subject, name=name, email=email, message=message)
        enquiry.save()
        # return render(request, 'index.html', {'success':"Message send successfully!"})
        return HttpResponse("Form submitted successfully")


    return render (request, 'index.html')

def downloadcv(request):
    return render(request, 'downloadcv.html')
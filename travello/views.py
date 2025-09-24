from django.shortcuts import render
from datetime import date
from .models import Destination
from django.shortcuts import redirect
from django.contrib import messages
# Create your views here.

def index(request):
    return render(request, 'index.html')

def home(request):
      context = {
         'current_date' : date.today(),
         'user_name' : 'Gokul',
      }

      dests = Destination.objects.all() 
      
      return render(request, 'home.html',{"context":context, 'dests': dests})


from django.shortcuts import render

# Create your views here.

def register(request):
      if request.method == 'POST':
            username = request.POST['username']
            fname = request.POST['fname']
            lname = request.POST['lname']
            email = request.POST['email']
            password1 = request.POST['password1']
            password2 = request.POST['password2']
            
            if password1 == password2:
               if not User.objects.filter(username=username).exists():
                  if not User.objects.filter(email=email).exists():
                     myuser = User.objects.create_user(username=username,email=email,password=password1,first_name=fname,last_name=lname)
                     myuser.save()
                     print('User Saved')
                     return redirect('/home')
                  else:
                     messages.info(request,"Email Already Registered")
               else:
                  messages.info(request,"Username Taken")
            else:
               messages.info(request,"Password Not Matching")
            
                  
      return render(request,'register.html')
from django.shortcuts import render,get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login,logout
from django.contrib.auth.decorators import login_required
from app.models import Materials,Users

def home(request):
    log = Users.objects.get(username=request.user.username)

    return render(request,"index.html",{"log":log})

def materials(request):
    materials = Materials.objects.all()

   
    standard_filter = request.GET.get("standard_filter")
    subject_filter = request.GET.get("subject_filter")
   

 
    if standard_filter:
        materials = materials.filter(standard=standard_filter)

    if subject_filter:
        materials = materials.filter(subject=subject_filter)

 
    subjects = Materials.objects.values_list('subject', flat=True).distinct()

    return render(request, "materials.html", {
        "materials": materials,
        "subjects": subjects,
    })
def register(request):
    if request.method=="POST":
        username=request.POST.get("username")
        email=request.POST.get("email")
        password=request.POST.get("password")

        login=Users(username=username,email=email,password=password)
        login.save()

    return render(request,"register.html")



def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        try:
            user = Users.objects.get(username=username)
            if user.password == password:  # plain text check (not secure)
                # manually create session
                request.session['user_id'] = user.id
                request.session['username'] = user.username
                return redirect('home')
            else:
                messages.error(request, 'Invalid password')
        except Users.DoesNotExist:
            messages.error(request, 'User does not exist')

    return render(request, 'login.html')

def user_logout(request):
    request.session.flush()
    return redirect('login')  

def upload(request):
    if request.method == "POST":
        front_page=request.FILES.get("front_page")
        material=request.FILES.get("material")
        name=request.POST.get("name")
        description=request.POST.get("description")
        standard=request.POST.get("standard")
        subject=request.POST.get("subject")

        upload=Materials(front_page=front_page,material=material,name=name,description=description,standard=standard,subject=subject)
        upload.save()

    return render(request,"upload.html")
@login_required
def admin_dashboard(request):
    users_count=Users.objects.count()
    books_count=Materials.objects.count()
    return render(request,"admin_dashboard.html",{"use_count":users_count,"book_count":books_count})
@login_required
def users(request):
    user_count=Users.objects.count()
    use=Users.objects.all()
    return render(request,"users.html",{"user":use,"user_count":user_count})
@login_required
def admin_materials(request):
    books_count=Materials.objects.count()
    material=Materials.objects.all()
    return render(request,"admin_materials.html",{"material":material,"book_count":books_count})

def edit_user(request,id):
    user=get_object_or_404(Users,id=id)
    if request.method=="POST":
        user.username=request.POST.get("username")
        user.email=request.POST.get("email")
        user.password=request.POST.get("password")

        
        user.save()
        return redirect('users')

    return render(request,"edit_user.html",{"user":user})

def delete_user(request,id):
    delete_user=get_object_or_404(Users,id=id)
    delete_user.delete()
    return redirect('users')

def add_user(request):
     if request.method=="POST":
        username=request.POST.get("username")
        email=request.POST.get("email")
        password=request.POST.get("password")

        login=Users(username=username,email=email,password=password)
        login.save()
        return redirect('users')

     return render(request,"add_user.html")

def edit_material(request,id):
    material=get_object_or_404(Materials,id=id)
    if request.method == "POST":
        material.front_page=request.FILES.get("front_page")
        material.material=request.FILES.get("material")
        material.name=request.POST.get("name")
        material.description=request.POST.get("description")
        material.standard=request.POST.get("standard")
        material.subject=request.POST.get("subject")

       
        material.save()
        return redirect('admin_materials')


    return render(request,"edit_material.html",{"material":material})



def delete_material(request,id):
    delete_material=get_object_or_404(Materials,id=id)
    delete_material.delete()
    return redirect('admin_materials')

def add_material(request):
    if request.method == "POST":
        front_page=request.FILES.get("front_page")
        material=request.FILES.get("material")
        name=request.POST.get("name")
        description=request.POST.get("description")
        standard=request.POST.get("standard")
        subject=request.POST.get("subject")

        upload=Materials(front_page=front_page,material=material,name=name,description=description,standard=standard,subject=subject)
        upload.save()
        return redirect('admin_materials')
    return render(request,"add_material.html")
def admin_login(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None and user.is_staff:  # only allow admin
            login(request, user)
            return redirect('admin_dashboard')
        else:
            return render(request, 'admin_login.html', {'error': 'Invalid credentials!'})
    return render(request, 'admin_login.html')

@login_required(login_url='admin_login')
def admin_logout(request):
    logout(request)
    return redirect('admin_login')
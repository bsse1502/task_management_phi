from django.http import  HttpResponse
from django.shortcuts import render,redirect
from tasks.forms import StudentProfileForm,ProfileForm,ImageModelForm
from tasks.models import Student



def home(request): 
    return render(request,"home.html")

def admin_dash(request):
    return render(request,"dashboard/admin.html")

def manager_dash(request):
    return render(request,"dashboard/manager.html")

def member_dash(request):
    return render(request,"dashboard/member.html")


# def create_task(request):
#     if request.method == 'POST' :
#         form = TaskForm(request.POST)
#         if form.is_valid():
#             form.save()
#             return redirect("admin_dashboard")
#     else:
#         form = TaskForm()
#     return render(request,'create_task.html',{'form':form})
    

# def student_form(request):
#     if request.method == 'POST':
#         form = StudentForm(request.POST)
#         if form.is_valid():
#             form.save()
#             return redirect("admin_dashboard")
#     else:
#         form = StudentForm()
#     return render(request,'student_form.html',{'form':form})

def add_student(request):
    if request.method == 'POST':
        student_form = StudentProfileForm(request.POST)
        profile_form = ProfileForm(request.POST,request.FILES)

        if student_form.is_valid() and profile_form.is_valid():
            student = student_form.save()
            profile = profile_form.save(commit=False)
            profile.student = student
            profile.save()  
            return redirect('student_list')
    else:
        student_form = StudentProfileForm()
        profile_form = ProfileForm()
    
    context = {
        'student_form':student_form,
        'profile_form':profile_form    
    }
    return render(request,"add_student.html",context)


def student_list(request):
    students = Student.objects.all()
    return render(request,'students_list.html',{'students':students})


def image_save(request):
    if request.method == "POST":
        form = ImageModelForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect('student-list')
        
    else:
        form = ImageModelForm()
    
    context = {
        'form':form    
    }
    return render(request,"image_list.html",context)
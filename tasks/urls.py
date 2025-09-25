from django.urls import path
from tasks.views import home,admin_dash, manager_dash,member_dash,add_student,student_list,image_save
urlpatterns = [
    path('home/',home),
    path('admin_dashboard/',admin_dash,name='admin_dashboard'),
    path('manager_dashboard/',manager_dash),
    path('member_dashboard/',member_dash),
    # path('create-task/',create_task),
    # path('student-form/',student_form),
    path('students-list/',student_list,name='student-list'),
    path('add-student/',add_student,name='add-student'),
    path('image-save',image_save,name="image-save")
]
from django.urls import path
from . import views

urlpatterns = [

    path('',views.home,name='home'),

    path('institution-login/',views.institution_login,name='institution_login'),

    path('dashboard/',views.dashboard,name='dashboard'),

    path('student-registration/',views.student_registration,name='student_registration'),

    path('exam/<int:qno>/',views.exam_page,name='exam_page'),

    path('result/',views.result_page,name='result_page'),

]
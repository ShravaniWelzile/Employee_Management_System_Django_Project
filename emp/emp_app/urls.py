from . import views
from django.urls import path

urlpatterns = [
    path('',views.GetHomePage),
    path('GetRegisterPage/', views.GetRegisterPage),
    path('GetLoginPage/', views.GetLoginPage),
    path('GetEmpCurdPage/', views.GetEmpCurdPage),

    path('GetShowAllEmp/',views.GetShowAllEmp),
    path('DeleteShowAllEmp/<int:eid>/',views.DeleteShowAllEmp,name='DeleteShowAllEmp'),
        
    path('RegisterEmp/',views.RegisterEmp),
    path('LoginEmp/',views.LoginEmp),
    path('AddEmp/',views.AddEmp),
    path('ShowEmp/',views.ShowEmp),
    path('UpdateEmp/',views.UpdateEmp),
    path('DeleteEmp/',views.DeleteEmp),
    path('LogOutEmp/',views.LogOutEmp),


    
]
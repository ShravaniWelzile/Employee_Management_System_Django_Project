from django.shortcuts import render
from . models import empinfo

from django.contrib.auth import logout

# Create your views here

def GetLoginPage(request):
    return render(request,'login.html')

def GetRegisterPage(request):
    return render(request,'register.html')

def GetHomePage(request):
     return render(request,'emp_curd.html')

def GetEmpCurdPage(request):
    return render(request,'emp_curd.html')


def RegisterEmp(request):
    empname=request.GET.get('empname')
    password=request.GET.get('password')
    salary=request.GET.get('salary')
    dept=request.GET.get('dept')
    eid=request.GET.get('eid')
    email=request.GET.get('email')
    phone=request.GET.get('phone')
    designation=request.GET.get('designation')
    date_of_joining=request.GET.get('date_of_joining')


    empinfo.objects.create(
        empname=empname,
        password=password,
        salary=salary,
        dept=dept,
        eid=eid,
        email=email,
        phone=phone,
        designation=designation,
        date_of_joining=date_of_joining,
    )

    return render(request,'login.html',{'msg':'Employee Registration Complete !'})

def LoginEmp(request):
    empname=request.GET['empname']
    password=request.GET['password']
    
    empdb=empinfo.objects.get(empname=empname)
    request.session['empname']=empname

    if empdb.password == password:
        return render(request,'home.html',{'msg':'Employee Login Successful !'})
    else:
        return render(request,'login.html',{'msg':'Incorrect Details! Try Again!'})


# curd operations

def AddEmp(request):
    try:
        empname=request.GET.get('empname')
        password=request.GET.get('password')
        salary=request.GET.get('salary')
        dept=request.GET.get('dept')
        eid=request.GET.get('eid')
        email=request.GET.get('email')
        phone=request.GET.get('phone')
        designation=request.GET.get('designation')
        date_of_joining=request.GET.get('date_of_joining')


        empinfo.objects.create(
            empname=empname,
            password=password,
            salary=salary,
            dept=dept,
            eid=eid,
            email=email,
            phone=phone,
            designation=designation,
            date_of_joining=date_of_joining,
        )

        return render(request,'emp_curd.html',{'msg':'Employee Addded Successfully !'})

    except Exception as e:
        e= 'Can not add Employee'
        return render(request,"emp_curd.html",{'msg':e})

def ShowEmp(request):
    try:
        empname=request.GET.get('empname')

        empdb=empinfo.objects.get(empname=empname)
        return render(request,'emp_curd.html',{'empdb':empdb})


    except Exception as e:
        e='empname doesnt match !'
        return render(request,'emp_curd.html',{'msg':'e'})


def UpdateEmp(request):
    empname=request.GET.get('empname')
    empdb=empinfo.objects.filter(empname=empname)

    empdb.update(
        password=request.GET.get('password'),
        salary=request.GET.get('salary'),
        dept=request.GET.get('dept'),
        eid=request.GET.get('eid'),
        email=request.GET.get('email'),
        phone=request.GET.get('phone'),
        designation=request.GET.get('designation'),
        date_of_joining=request.GET.get('date_of_joining')
    )
    return render(request,'emp_curd.html',{'empdb':empdb,'msg':'Employee details Updated !'})

def DeleteEmp(request):
    empname=request.GET.get('empname')
    empinfo.objects.filter(empname=empname).delete()
    return render(request,'emp_curd.html',{'msg':'Employee Deleted !'})


def GetShowAllEmp(request):
    empdb=empinfo.objects.all()
    return render(request,"show_all.html",{'empdb':empdb})

def DeleteShowAllEmp(request,eid):
        empname = request.GET.get('empname')
        empinfo.objects.filter(eid=eid).delete() 
        empdb = empinfo.objects.all()
        return render(request,"show_all.html",{'empdb':empdb,'msg':' Deleted !!!'})


def LogOutEmp(request):
    logout(request)
    return render(request,"login.html",{'msg':'Employee LogOut done !'})
    
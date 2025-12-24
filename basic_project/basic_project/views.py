from django.shortcuts import render,redirect
from studentapp.models import *

def studentlistpage(request):
    data1=StudentInfoModel.objects.all()
    context={
        'students':data1
    }
    
    return render(request,'studentlistpage.html',context)

def addstudentpage(request):

    if request.method=='POST':
        fname=request.POST.get('Name')
        femail=request.POST.get('Email')
        fage=request.POST.get('Age')
        fcourse=request.POST.get('Course')
        faddress=request.POST.get('Address')

        students=StudentInfoModel(
            name=fname,
            email=femail,
            age=fage,
            course=fcourse,
            address=faddress,
        )
        students.save()
        return redirect('studentlistpage')
    return render(request,'addstudentpage.html')

def editpage(request, id):
    students = StudentInfoModel.objects.get(id=id)

    if request.method=='POST':
        fname=request.POST.get('Name')
        femail=request.POST.get('Email')
        fage=request.POST.get('Age')
        fcourse=request.POST.get('Course')
        faddress=request.POST.get('Address')

        students=StudentInfoModel(
            id=id,
            name=fname,
            email=femail,
            age=fage,
            course=fcourse,
            address=faddress,
        )
        students.save()
        return redirect('studentlistpage')

    context = {
        'student': students
    }
    return render(request, 'editstudentpage.html', context)


def deletepage(request,id):
    StudentInfoModel.objects.get(id=id).delete()
    return redirect('studentlistpage')


from django.shortcuts import render,redirect
from app.models import *
from app.forms import *

def department_list(r):
    dep_data=DepartmentModel.objects.all()
    context={
        'dep_data':dep_data
    }
    return render(r,'department_list.html',context)

def add_department(r):
    if r.method=='POST':
        dept_form=departmentForm(r.POST)

        if dept_form.is_valid():
            dept_form.save()
            return redirect('department_list')
    else:
        dept_form=departmentForm()
    context={
        'dept_form':dept_form

    }
            
    return render(r,'add_department.html',context)

def edit_department(r,id):
    dep=DepartmentModel.objects.get(id=id)
    if r.method=='POST':
        dept_form=departmentForm(r.POST,instance=dep)

        if dept_form.is_valid():
            dept_form.save()
            return redirect('department_list')
    else:
        dept_form=departmentForm(instance=dep)
    context={
        'dept_form':dept_form

    }
    return render(r,'edit_department.html',context)

def delete_department(r):
    DepartmentModel.objects.get(id=id).delete()
    return  redirect('department_list')


def info_list(r):
    info=infomodel.objects.all()
    return render(r,'info_list.html',{'info':info})

def addinfo(r):
    if r.method=='POST':
        info_form=infomodelform(r.POST)
        if info_form.is_valid():
            info_form.save()
            return redirect('info_list')
    else:
     
     info_form=infomodelform()

    context={
        'info_form':info_form
    }
   
    return render(r,'addinfo.html',context)

def edit_info(r,id):
    info_data=infomodel.objects.get(id=id)
    if r.method=='POST':
        info_form=infomodelform(r.POST,instance=info_data)
        if info_form.is_valid():
            info_form.save()
            return redirect('info_list')
    else:
     
     info_form=infomodelform(instance=info_data)
     
    context={
        'info_form':info_form
    }
    return render(r,'edit_department.html',context)

def delete_info(r,id):
    infomodel.objects.get(id=id).delete()
    return redirect('info_list')
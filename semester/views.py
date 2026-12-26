from django.shortcuts import render,redirect

# Create your views here.

from .models import Sem
from Topics.models import Topics
from Subjects.models import Subjects

# Create your views here.
def home(request):
    data=Sem.objects.all()
    for sem in data:
        sem.total=Subjects.objects.filter(sem_id=sem).count
        sem.theory=Subjects.objects.filter(sem_id=sem,sub_nature='Theory').count()
        sem.practical=Subjects.objects.filter(sem_id=sem,sub_nature='Practical').count()
    context={
        "data":data,
    }
    return render(request,"semester/home.html",context)

def add(request):
    data=Sem.objects.all()
    try:
        if(request.method=="POST"):
            print("hello")
            sem_id=request.POST.get("sem_id")
            sem_name=request.POST.get("sem_name")
            desc=request.POST.get("desc")
            created_at=request.POST.get("created_at")
                 
            Sem.objects.create(
                sem_id=sem_id,
                sem_name=sem_name,
                desc=desc,
                created_at=created_at,
            )
            print("added")
            return redirect("allsem")
    except Exception as e:
        print("error:",e)
    return render(request,"semester/add.html")


def update(request,sem_id):
    try:
        data=Sem.objects.get(sem_id=sem_id)
        if(request.method=="POST"):
            sem_id=request.POST.get("sem_id")
            sem_name=request.POST.get("sem_name")
            desc=request.POST.get("desc")
            created_at=request.POST.get("created_at")
    
            data.sem_id=sem_id
            data.sem_name=sem_name
            data.desc=desc
            data.created_at=created_at
            data.save()
            print("Updated")
            return redirect("allsem")
        
    except Sem.DoesNotExist:
        context2={
            "error":"Not found subject with this name"
        }
        return render(request,"semester/update.html",context2)

    context={
        "data":data
    }
    return render(request,"semester/update.html",context)


def delete(request,sem_id):
    data=Sem.objects.get(sem_id=sem_id)
    data.delete()
    return redirect("allsem")



def singlesem(request,sem_id):
    try:
        s_data=Sem.objects.get(sem_id=sem_id)
        data=Subjects.objects.filter(sem_id=s_data.sem_id)
        context={
            
            "data":data
        }
    except Exception as e:
        context={
            "error":"Not found Subject with this name"
        }
    return render(request,"semester/singlesem.html",context)



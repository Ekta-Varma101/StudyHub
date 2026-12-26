from django.urls import path
from .import views

urlpatterns=[
    path('',views.home,name="allsem"),
    path('add/',views.add,name="add"),
    path('update/<int:sem_id>',views.update,name="update"),
    path('delete/<int:sem_id>',views.delete,name="delete"),
    path('singlesem/<int:sem_id>',views.singlesem,name="singlesem"),

]
from django.urls import path
from myapp import views

urlpatterns = [
    path('',views.index,name="index"),
    path('add',views.add,name='add'),
    path('addform',views.addform,name='addform'),
    path('data',views.data,name='data'),
    path("select<str:name>", views.select, name="select"),
    path("editData<int:id>",views.editData,name="update"),
    path('delet<int:id>', views.delet,name='delete'),


    
]
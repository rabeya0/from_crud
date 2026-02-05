
from django.urls import path
from app.views import *

urlpatterns = [
    path('',department_list, name='department_list'),
    path('add_department/',add_department, name='add_department'),
    path('edit_department/<int:id>/',edit_department, name='edit_department'),
    path('delete_department/<int:id>/',delete_department, name='delete_department'),

    path('info_list/',info_list, name='info_list'),
    path('addinfo',addinfo, name='addinfo'),
    path('delete_info/<int:id>/',delete_info, name='delete_info'),
    path('edit_info/<int:id>/',edit_info, name='edit_info'),

]

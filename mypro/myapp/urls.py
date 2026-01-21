from django.urls import path
from . import views
urlpatterns=[
    path('',views.register,name='register'),
    path('users/',views.user_list,name='user_list'),
    path('edit/<str:user_id>/',views.edit_user,name='edit_user'),
    path('delete/<str:user_id>/',views.delete_user,name='delete_user'),

]
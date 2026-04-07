from django.urls import path,include

from jeremi_app.views import control, delete, manage,  user_view
 
urlpatterns = [
     
    path('control/', control,name='control'),
    path('',manage,name='manage'),
    path('user_view/<int:pk>/user', user_view , name='view'),
    path('delete/<int:pk>/user', delete , name='delete'),
 
]
 
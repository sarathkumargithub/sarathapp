from django.urls import path
from.views import *

urlpatterns = [
    path('/user/',user_add),
    path('/user_ui',user_ui),
    path('user/delete/<int:id>/', deleteuser, name='delete_user'),
    path('user/update/<int:id>/', updateuser , name='update_user'),


]

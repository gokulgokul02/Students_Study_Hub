from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name="home"),
    path('materials', views.materials, name="materials"),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('register', views.register, name="register"),
    path('upload', views.upload, name="upload"),
    path('admin_dashboard', views.admin_dashboard, name="admin_dashboard"),
    path('users', views.users, name="users"),
    path('admin_materials', views.admin_materials, name="admin_materials"),
    
    #admin_user
    path('edit_user/<int:id>/',views.edit_user,name="edit_user"),
    path('delete_user/<int:id>/',views.delete_user,name="delete_user"),
    #admin_materials
    path('edit_material/<int:id>/',views.edit_material,name="edit_material"),
    path('delete_material/<int:id>/',views.delete_material,name="delete_material"),

    path('add_user',views.add_user,name="add_user"),
    path('add_material',views.add_material,name="add_material"),

    #admin_login
    path('admin_login/', views.admin_login, name='admin_login'),
    path('accounts/login/', views.admin_login, name='login_redirect'),

    path('admin_logout/', views.admin_logout, name='admin_logout'),



]

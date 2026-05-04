from django.urls import path
from . import views

urlpatterns = [
    path('', views.post_list_view, name='post_list'),
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('create/', views.post_create_view, name='post_create'),
    path('delete/<int:pk>/', views.post_delete_view, name='post_delete'),
]

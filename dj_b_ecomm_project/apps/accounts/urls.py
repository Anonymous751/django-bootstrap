from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
<<<<<<< HEAD
    path('logout/', views.logout_view, name='logout'),
=======
    path("dashboard/", views.dashboard_view, name="dashboard"),
    path('logout/', views.logout_view, name='logout'),

>>>>>>> 6a671d0 (All Product and Cart Features Done...)
]
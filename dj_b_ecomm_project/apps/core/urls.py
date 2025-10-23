
from django.urls import path
from . import views
<<<<<<< HEAD
=======
from django.conf import settings
from django.conf.urls.static import static 
>>>>>>> 6a671d0 (All Product and Cart Features Done...)

urlpatterns = [
    path('', views.homepage_view, name="home"),
    path("about/", views.about_view, name="about"),
    path("contact/", views.contact_view, name="contact"),
]
<<<<<<< HEAD
=======

>>>>>>> 6a671d0 (All Product and Cart Features Done...)

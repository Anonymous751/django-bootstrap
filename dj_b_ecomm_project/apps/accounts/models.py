from django.db import models
<<<<<<< HEAD

# Create your models here.
=======
from django.contrib.auth.models import AbstractUser

# Create your models here.
class CustomUser(AbstractUser):
    profile_image = models.ImageField(upload_to="profiles/", null=True, blank=True)
>>>>>>> 6a671d0 (All Product and Cart Features Done...)

from django.contrib import admin
<<<<<<< HEAD

# Register your models here.
=======
from apps.accounts.models import CustomUser
from django.contrib.auth.admin import UserAdmin


# Register your models here.

@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    model = CustomUser
    list_display = ('username', 'email', 'is_staff', 'is_active')
>>>>>>> 6a671d0 (All Product and Cart Features Done...)

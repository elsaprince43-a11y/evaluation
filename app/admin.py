from django.contrib import admin
from django.contrib.auth.models import User

from app import models

# Register your models here.

admin.site.register(models.Student)
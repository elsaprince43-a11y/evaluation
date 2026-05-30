
from django.urls import path

from app import views

urlpatterns = [
   path("stdadd",views.student_add,name="stdadd"),
    path("stdview",views.student_view,name="stdview"),
    path("delete_data/<int:id>/",views.student_delete,name="delete_data"),
    path("update_data/<int:id>/",views.student_update,name="update_data")



]
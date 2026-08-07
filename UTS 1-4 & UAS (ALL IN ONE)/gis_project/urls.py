from django.contrib import admin
from django.urls import path
from mapapp import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.map_view, name="map"),
    path("api/drawings/save/", views.save_drawing, name="save_drawing"),
    path("api/drawings/color/<int:drawing_id>/", views.update_drawing_color, name="update_drawing_color"),
    path("api/drawings/delete/<int:drawing_id>/", views.delete_drawing, name="delete_drawing"),
]

from django.contrib import admin
from django.urls import include, path

admin.site.site_header = "It's Exam Babe — Admin Portal"
admin.site.site_title = "It's Exam Babe Admin"
admin.site.index_title = "JNTUH R22 Quiz & Examination Management"

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('portal.urls')),
]

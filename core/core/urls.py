from django.contrib import admin
from django.urls import path, include
from leads.views import lead_form, success, export_leads_csv, lead_list

urlpatterns = [
    path("admin/", admin.site.urls),

    path("", lead_form, name="lead_form"),
    path("success/", success, name="success"),
    path("export-csv/", export_leads_csv, name="export_leads_csv"),
    path("list/", lead_list, name="lead_list"),

    path("accounts/", include("django.contrib.auth.urls")),
]

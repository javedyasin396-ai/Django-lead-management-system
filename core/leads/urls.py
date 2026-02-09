from django.urls import path
from .views import lead_form, success, export_leads_csv, lead_list

urlpatterns = [
    path("", lead_form, name="lead_form"),
    path("success/", success, name="success"),
    path("list/", lead_list, name="lead_list"),
    path("export-csv/", export_leads_csv, name="export_leads_csv"),
]

from django.shortcuts import render, redirect
from django.core.mail import send_mail
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
import csv
from .models import Lead


def lead_form(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        message = request.POST.get("message")

        if not name or not email or not phone:
            return render(request, "leads/lead_form.html", {
                "error": "Name, Email, and Phone are required"
            })

        Lead.objects.create(
            name=name,
            email=email,
            phone=phone,
            message=message
        )

        send_mail(
            subject="We received your inquiry",
            message="Thank you for contacting us. We will get back to you soon.",
            from_email="allanboy14700@gmail.com",
            recipient_list=[email],
        )

        return redirect("success")

    return render(request, "leads/lead_form.html")


def success(request):
    return render(request, "leads/success.html")


@login_required
def lead_list(request):
    leads = Lead.objects.all().order_by("-id")
    return render(request, "leads/lead_list.html", {"leads": leads})


@login_required
def export_leads_csv(request):
    response = HttpResponse(content_type="text/csv")
    response["Content-Disposition"] = 'attachment; filename="leads.csv"'

    writer = csv.writer(response)
    writer.writerow(["Name", "Email", "Phone", "Status"])

    for lead in Lead.objects.all():
        writer.writerow([lead.name, lead.email, lead.phone, lead.status])

    return response
print("FORM SUBMITTED SUCCESSFULLY")
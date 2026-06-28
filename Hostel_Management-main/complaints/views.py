from django.shortcuts import render, redirect
from accounts.views import admin_required, student_required
from .models import Complaint
from students.models import Student


from django.shortcuts import render, redirect
from .models import Complaint
from students.models import Student
from django.contrib import messages

# Add complaint (student side)
@student_required
def add_complaint(request):
    student_id = request.session.get('student_id')
    student = Student.objects.get(id=student_id)

    if request.method == "POST":
        title = request.POST.get("title")
        description = request.POST.get("description")

        Complaint.objects.create(
            student=student,
            title=title,
            description=description
        )
        messages.success(request, "Complaint submitted successfully")
        return redirect("student_dashboard")

    return render(request, "add_complaint.html", {"student": student})


@admin_required
def view_complaints(request):

    # Check if a student is logged in
    student_id = request.session.get('student_id')

    if student_id:
        # Student sees only their own complaints
        student = Student.objects.get(id=student_id)
        complaints = Complaint.objects.filter(student=student)
    else:
        # Admin or Warden sees all complaints
        complaints = Complaint.objects.all()

    return render(request, "view_complaints.html", {"complaints": complaints})



def resolve_complaint(request,id):

    complaint = Complaint.objects.get(id=id)

    complaint.status = "Resolved"
    complaint.save()

    return redirect("view_complaints")
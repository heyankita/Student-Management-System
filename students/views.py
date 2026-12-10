from datetime import date
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Q
from django.shortcuts import get_object_or_404, redirect, render
from .forms import StudentForm, AttendanceForm
from .models import Student, Attendance


@login_required
def dashboard(request):
    today = date.today()
    context = {
        "student_count": Student.objects.count(),
        "present_today": Attendance.objects.filter(date=today, status="Present").count(),
        "absent_today": Attendance.objects.filter(date=today, status="Absent").count(),
        "recent_students": Student.objects.order_by("-joined_on")[:5],
    }
    return render(request, "students/dashboard.html", context)


@login_required
def student_list(request):
    query = request.GET.get("q", "").strip()
    students = Student.objects.all()
    if query:
        students = students.filter(
            Q(name__icontains=query) |
            Q(roll_number__icontains=query) |
            Q(email__icontains=query)
        )
    return render(request, "students/student_list.html", {"students": students, "query": query})


@login_required
def student_add(request):
    form = StudentForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Student record added successfully.")
        return redirect("student_list")
    return render(request, "students/student_form.html", {"form": form, "page_title": "Add Student"})


@login_required
def student_edit(request, pk):
    student = get_object_or_404(Student, pk=pk)
    form = StudentForm(request.POST or None, instance=student)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Student record updated.")
        return redirect("student_list")
    return render(request, "students/student_form.html", {"form": form, "page_title": "Update Student"})


@login_required
def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == "POST":
        student.delete()
        messages.success(request, "Student record deleted.")
        return redirect("student_list")
    return render(request, "students/student_confirm_delete.html", {"student": student})


@login_required
def attendance_list(request):
    records = Attendance.objects.select_related("student").all()
    selected_date = request.GET.get("date", "")
    if selected_date:
        records = records.filter(date=selected_date)
    return render(request, "students/attendance_list.html", {
        "records": records,
        "selected_date": selected_date,
    })


@login_required
def attendance_mark(request):
    form = AttendanceForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        record = form.save(commit=False)
        Attendance.objects.update_or_create(
            student=record.student,
            date=record.date,
            defaults={"status": record.status},
        )
        messages.success(request, "Attendance saved.")
        return redirect("attendance_list")
    return render(request, "students/attendance_form.html", {"form": form})

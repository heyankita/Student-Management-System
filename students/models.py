from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    roll_number = models.CharField(max_length=20, unique=True)
    email = models.EmailField(unique=True)
    course = models.CharField(max_length=80)
    semester = models.PositiveSmallIntegerField()
    phone = models.CharField(max_length=15, blank=True)
    joined_on = models.DateField(auto_now_add=True)

    class Meta:
        ordering = ["roll_number"]

    def __str__(self):
        return f"{self.roll_number} - {self.name}"


class Attendance(models.Model):
    PRESENT = "Present"
    ABSENT = "Absent"
    STATUS_CHOICES = [
        (PRESENT, "Present"),
        (ABSENT, "Absent"),
    ]

    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name="attendance_records")
    date = models.DateField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default=PRESENT)

    class Meta:
        ordering = ["-date", "student__roll_number"]
        constraints = [
            models.UniqueConstraint(fields=["student", "date"], name="one_attendance_per_student_per_day")
        ]

    def __str__(self):
        return f"{self.student.name} - {self.date} - {self.status}"

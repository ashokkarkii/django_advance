
from django.shortcuts import render, redirect, get_object_or_404
from .models import Students


# CREATE
def create(request):
    if request.method == "POST":
        name = request.POST.get("name")
        age = request.POST.get("age")
        email = request.POST.get("email")

        Students.objects.create(
            name=name,
            age=age,
            email=email
        )

        return redirect("read")

    return render(request, "create.html")


# READ
def read(request):
    students = Students.objects.all()

    return render(request, "show.html", {
        "students": students
    })


# UPDATE
def update(request, id):
    student = get_object_or_404(Students, id=id)

    if request.method == "POST":
        student.name = request.POST.get("name")
        student.age = request.POST.get("age")
        student.email = request.POST.get("email")

        student.save()

        return redirect("read")

    return render(request, "update.html", {
        "student": student
    })


# DELETE
def delete(request, id):
    student = get_object_or_404(Students, id=id)

    if request.method == "POST":
        student.delete()
        return redirect("read")

    return redirect("read")

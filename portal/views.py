from django.shortcuts import render


def home(request):
    return render(request, "portal/home.html")


def about(request):
    return render(request, "portal/about.html")


def students(request):
    student_list = [
        {"name": "Alice", "course": "Python"},
        {"name": "Bob", "course": "Java"},
        {"name": "Charlie", "course": "Django"},
    ]

    return render(request, "portal/students.html", {
        "students": student_list
    })


def contact(request):
    return render(request, "portal/contact.html")
from django.shortcuts import render, redirect
from .models import User
from .forms import AddressForm, StudentInfoForm, ContactForm, UserForm


def home(request):
    if "user_id" not in request.session:
        return redirect("login")

    students = User.objects.all()
    return render(request, "home.html", {"students": students})


def enroll(request):
    if request.method == "POST":
        address_form = AddressForm(request.POST)
        student_form = StudentInfoForm(request.POST)
        contact_form = ContactForm(request.POST)
        user_form = UserForm(request.POST)

        if address_form.is_valid() and student_form.is_valid() and contact_form.is_valid() and user_form.is_valid():

            # Save address first
            address = address_form.save()

            # Save student info with address
            student_info = student_form.save(commit=False)
            student_info.address = address
            student_info.save()

            # Save contact info
            contact = contact_form.save()

            # Save user
            user = user_form.save(commit=False)
            user.student_info = student_info
            user.contact = contact
            user.save()
            user_form.save_m2m()  # Save subjects

            return redirect("login")

    else:
        address_form = AddressForm()
        student_form = StudentInfoForm()
        contact_form = ContactForm()
        user_form = UserForm()

    return render(request, "enroll.html", {
        "address_form": address_form,
        "student_form": student_form,
        "contact_form": contact_form,
        "user_form": user_form
    })


def login_view(request):
    if request.method == "POST":
        student_id = request.POST.get("student_id")
        password = request.POST.get("password")

        try:
            user = User.objects.get(student_id=student_id, password=password)
            request.session["user_id"] = user.id
            return redirect("home")
        except User.DoesNotExist:
            return render(request, "login.html", {"error": "Invalid login"})

    return render(request, "login.html")


def logout_view(request):
    request.session.flush()
    return redirect("login")


def student_profile(request, user_id):
    student = User.objects.get(id=user_id)
    return render(request, "profile.html", {"user": student})


def edit_profile(request):
    if "user_id" not in request.session:
        return redirect("login")

    user = User.objects.get(id=request.session["user_id"])
    student = user.student_info
    contact = user.contact
    address = student.address

    if request.method == "POST":
        address_form = AddressForm(request.POST, instance=address)
        student_form = StudentInfoForm(request.POST, instance=student)
        contact_form = ContactForm(request.POST, instance=contact)
        user_form = UserForm(request.POST, instance=user)

        if address_form.is_valid() and student_form.is_valid() and contact_form.is_valid() and user_form.is_valid():
            address_form.save()
            student_form.save()
            contact_form.save()
            user_form.save()
            return redirect("student_profile", user_id=user.id)

    else:
        address_form = AddressForm(instance=address)
        student_form = StudentInfoForm(instance=student)
        contact_form = ContactForm(instance=contact)
        user_form = UserForm(instance=user)

    return render(request, "edit_profile.html", {
        "address_form": address_form,
        "student_form": student_form,
        "contact_form": contact_form,
        "user_form": user_form
    })

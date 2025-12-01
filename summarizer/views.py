from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from django.contrib.auth import logout
from transformers import pipeline
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User

def register(request):
    if request.method == "POST":
        username = request.POST["username"]
        email = request.POST["email"]
        password = request.POST["password1"]
        confirm = request.POST["password2"]

        if password == confirm:
            User.objects.create_user(username=username, email=email, password=password)
            return redirect('login')
        else:
            return render(request, "register.html", {"error": "Passwords do not match!"})
    return render(request, "register.html")

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('summarizer')
        else:
            return render(request, "login.html", {"error": "Invalid credentials"})
    
    return render(request, "login.html")


def logout_view(request):
    logout(request)
    return redirect('login')  

def reset_password(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password1 = request.POST.get("password1")
        password2 = request.POST.get("password2")

        if password1 != password2:
            return render(request, "reset_password.html", {"error": "Passwords do not match!"})

        try:
            user = User.objects.get(username=username)
            user.set_password(password1)
            user.save()
            return redirect('login')
        except User.DoesNotExist:
            return render(request, "reset_password.html", {"error": "User not found!"})

    return render(request, "reset_password.html")  # ✅ this loads your page

from django.shortcuts import render
from transformers import pipeline

# Load model once
summarizer = pipeline("summarization", model="facebook/bart-large-xsum")

def summarizer_view(request):
    summary = ""
    text = ""

    if request.method == "POST":
        text = request.POST.get("text", "").strip()
        if text:
            result = summarizer(text, max_length=20, min_length=10, do_sample=False)
            summary = result[0]['summary_text']

    return render(request, "summarizer.html", {"summary": summary, "text": text})




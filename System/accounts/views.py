from django.shortcuts import render, redirect

from django.contrib.auth.models import User

from django.contrib.auth import (
    authenticate,
    login,
    logout
)

from django.contrib import messages
from submissions.models import Submission


def register_view(request):

    if request.method == "POST":

        username = request.POST.get('username')

        email = request.POST.get('email')

        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():

            messages.error(
                request,
                "Username already exists"
            )

            return redirect('/register/')

        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        return redirect('/login/')

    return render(request, 'register.html')


def login_view(request):

    if request.method == "POST":

        username = request.POST.get('username')

        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            return redirect('/')

        else:

            messages.error(
                request,
                "Invalid username or password"
            )

    return render(request, 'login.html')


def logout_view(request):

    logout(request)

    return redirect('/')

def profile_view(request):

    if not request.user.is_authenticated:

        return redirect('/login/')

    submissions = Submission.objects.filter(
        user=request.user
    )

    accepted = submissions.filter(
        status="Accepted"
    ).count()

    wrong = submissions.filter(
        status="Wrong Answer"
    ).count()

    runtime = submissions.filter(
        status="Runtime Error"
    ).count()

    recent_submissions = submissions.order_by(
        '-created_at'
    )[:5]

    return render(request, 'profile.html', {

        'submissions_count': submissions.count(),

        'accepted_count': accepted,

        'wrong_count': wrong,

        'runtime_count': runtime,

        'recent_submissions': recent_submissions,

    })
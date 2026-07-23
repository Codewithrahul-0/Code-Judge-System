from django.shortcuts import (
    render,
    redirect,
    get_object_or_404
)

from django.contrib.auth.models import User

from django.contrib.auth import (
    authenticate,
    login
)

from problems.models import Problem

from submissions.models import Submission
from django.contrib import messages

# ADMIN LOGIN

def admin_login(request):

    if request.user.is_authenticated and request.user.is_superuser:

        return redirect('/dashboard/')

    if request.method == "POST":

        username = request.POST.get(
            'username'
        )

        password = request.POST.get(
            'password'
        )

        user = authenticate(

            request,

            username=username,

            password=password

        )

        if user is not None and user.is_superuser:

            login(request, user)

            return redirect('/dashboard/')

    return render(request, 'admin_login.html')


# DASHBOARD

def admin_dashboard(request):

    if not request.user.is_authenticated:

        return redirect('/dashboard/login/')


    if not request.user.is_superuser:

        return redirect('/')

    total_users = User.objects.filter(
        is_superuser=False
    ).count()

    total_problems = Problem.objects.count()

    total_submissions = Submission.objects.count()

    accepted_submissions = Submission.objects.filter(
        status='Accepted'
    ).count()

    recent_submissions = Submission.objects.order_by(
        '-created_at'
    )[:10]

    recent_users = User.objects.filter(
        is_superuser=False
    ).order_by(
        '-date_joined'
    )[:5]

    problems = Problem.objects.order_by(
        '-created_at'
    )[:5]

    return render(request, 'admin_dashboard.html', {

        'total_users': total_users,

        'total_problems': total_problems,

        'total_submissions': total_submissions,

        'accepted_submissions': accepted_submissions,

        'recent_submissions': recent_submissions,

        'recent_users': recent_users,

        'problems': problems,

    })


# MANAGE PROBLEMS

def manage_problems(request):

    if not request.user.is_superuser:

        return redirect('/')

    problems = Problem.objects.all().order_by(
        '-created_at'
    )

    return render(request, 'manage_problems.html', {

        'problems': problems

    })

def add_problem(request):

    if not request.user.is_superuser:

        return redirect('/')

    if request.method == "POST":

        Problem.objects.create(

            title=request.POST.get('title'),

            description=request.POST.get(
                'description'
            ),

            difficulty=request.POST.get(
                'difficulty'
            ),

            testcase_input=request.POST.get(
                'testcase_input'
            ),

            expected_output=request.POST.get(
                'expected_output'
            ),

            acceptance=0,

            solved_count=0

        )

        messages.success(

            request,

            'Problem Added Successfully'

        )

        return redirect('/dashboard/problems/')

    return render(request, 'add_problem.html')

def edit_problem(request, id):

    if not request.user.is_superuser:

        return redirect('/')

    problem = get_object_or_404(

        Problem,

        id=id

    )

    if request.method == "POST":

        problem.title = request.POST.get(
            'title'
        )

        problem.description = request.POST.get(
            'description'
        )

        problem.difficulty = request.POST.get(
            'difficulty'
        )

        problem.testcase_input = request.POST.get(
            'testcase_input'
        )

        problem.expected_output = request.POST.get(
            'expected_output'
        )

        problem.save()

        return redirect('/dashboard/problems/')

    return render(request, 'edit_problem.html', {

        'problem': problem

    })

def delete_problem(request, id):

    if not request.user.is_superuser:

        return redirect('/')

    problem = get_object_or_404(

        Problem,

        id=id

    )

    problem.delete()

    return redirect('/dashboard/problems/')
# MANAGE USERS

def manage_users(request):

    if not request.user.is_superuser:

        return redirect('/')

    users = User.objects.filter(
        is_superuser=False
    ).order_by('-date_joined')

    return render(request, 'manage_users.html', {

        'users': users

    })


# MANAGE SUBMISSIONS

def manage_submissions(request):

    if not request.user.is_superuser:

        return redirect('/')

    submissions = Submission.objects.all().order_by(
        '-created_at'
    )

    return render(request, 'manage_submissions.html', {

        'submissions': submissions

    })
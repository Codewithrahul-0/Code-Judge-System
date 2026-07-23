from django.shortcuts import (
    render,
    redirect,
    get_object_or_404
)

from .models import Submission

from django.contrib.auth.models import User

from django.db.models import Count


def submissions_list(request):

    if not request.user.is_authenticated:

        return redirect('/login/')

    submissions = Submission.objects.filter(
        user=request.user
    ).order_by('-created_at')

    return render(request, 'submissions.html', {

        'submissions': submissions

    })


def submission_detail(request, id):

    if not request.user.is_authenticated:

        return redirect('/login/')

    submission = get_object_or_404(

        Submission,

        id=id,

        user=request.user

    )

    return render(request, 'submission_detail.html', {

        'submission': submission

    })


def leaderboard(request):

    users = User.objects.annotate(

        solved=Count(
    'submission',
    filter=None
),

accepted=Count(
    'submission',
    filter=None
)

    ).order_by('-solved')

    return render(request, 'leaderboard.html', {

        'users': users

    })
from django.shortcuts import (
    render,
    get_object_or_404
)

from django.core.paginator import Paginator

from .models import Problem


def problem_list(request):

    problems = Problem.objects.all()

    search = request.GET.get('search')

    difficulty = request.GET.get('difficulty')

    if search:

        problems = problems.filter(
            title__icontains=search
        )

    if difficulty:

        problems = problems.filter(
            difficulty=difficulty
        )

    paginator = Paginator(
        problems,
        10
    )

    page_number = request.GET.get('page')

    problems = paginator.get_page(
        page_number
    )

    return render(request, 'problem_list.html', {

        'problems': problems

    })


def problem_detail(request, id):

    problem = get_object_or_404(
        Problem,
        id=id
    )

    return render(request, 'problem_detail.html', {

        'problem': problem

    })
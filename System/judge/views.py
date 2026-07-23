from django.shortcuts import (
    render,
    redirect,
    get_object_or_404
)

from problems.models import Problem

from submissions.models import Submission

import subprocess

import tempfile


def home(request):

    problems = Problem.objects.all()

    total_problems = problems.count()

    total_submissions = sum(
        problem.solved_count for problem in problems
    )

    return render(request, 'home.html', {

        'problems': problems,

        'total_problems': total_problems,

        'total_submissions': total_submissions,

    })


def run_code(request):

    if request.method == "POST":

        if not request.user.is_authenticated:

            return redirect('/login/')

        code = request.POST.get('code')
        language = request.POST.get(
            'language'
         )

        problem_id = request.POST.get('problem_id')

        custom_input = request.POST.get(
            'custom_input'
        )

        problem = Problem.objects.get(
            id=problem_id
        )

        if custom_input:

            test_input = custom_input

        else:

            test_input = problem.testcase_input

        try:

            with tempfile.NamedTemporaryFile(
                suffix=".py",
                delete=False,
                mode='w'
            ) as file:

                file.write(code)

                temp_file = file.name

            if language == "python":

              command = ['python', temp_file]

            elif language == "cpp":

              command = ['g++', temp_file]

            elif language == "java":

              command = ['java', temp_file]

            else:

               command = ['python', temp_file]


            result = subprocess.run(

              command,

                input=test_input,

                text=True,

                capture_output=True,

                timeout=5

            )

            output = result.stdout.strip()
            error_output = result.stderr.strip()

            visible_expected = problem.expected_output.strip()

            hidden_expected = (
                problem.hidden_output.strip()
                if problem.hidden_output
                else visible_expected
)

            if error_output:

                status = "Runtime Error"

                output = error_output

            elif (
                output == visible_expected
                or output == hidden_expected
            ):

                status = "Accepted"

                problem.solved_count += 1

                problem.save()

            else:

                 status = "Wrong Answer"

        except subprocess.TimeoutExpired:

            output = "Code execution timed out."

            expected = problem.expected_output

            status = "Time Limit Exceeded"

        except Exception as e:

            output = str(e)

            expected = problem.expected_output

            status = "Runtime Error"

        Submission.objects.create(

            user=request.user,

            problem=problem,

            code=code,

            output=output,

            status=status

        )

        return render(request, 'result.html', {

            'problem': problem,

            'output': output,

            'expected': visible_expected,

            'status': status,

            'code': code,

            'custom_input': test_input,

        })

    return redirect('/')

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
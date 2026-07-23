from django.contrib import admin

from .models import Problem


@admin.register(Problem)
class ProblemAdmin(admin.ModelAdmin):

    list_display = (

        'id',

        'title',

        'difficulty',

        'acceptance',

        'solved_count',

        'created_at'

    )

    search_fields = (

        'title',

        'difficulty'

    )

    list_filter = (

        'difficulty',

    )

    ordering = (

        '-created_at',

    )

    fieldsets = (

        (

            'Problem Information',

            {

                'fields': (

                    'title',

                    'description',

                    'difficulty'

                )

            }

        ),

        (

            'Judge Testcases',

            {

                'fields': (

                    'testcase_input',

                    'expected_output',

                    'hidden_input',

                    'hidden_output'

                )

            }

        ),

        (

            'Statistics',

            {

                'fields': (

                    'acceptance',

                    'solved_count'

                )

            }

        ),

    )
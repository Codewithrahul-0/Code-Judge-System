from django.contrib import admin

from .models import Submission


@admin.register(Submission)
class SubmissionAdmin(admin.ModelAdmin):

    list_display = (

        'id',

        'user',

        'problem',

        'status',

        'created_at'

    )

    search_fields = (

        'user__username',

        'problem__title'

    )

    list_filter = (

        'status',

    )

    ordering = (

        '-created_at',

    )

    readonly_fields = (

        'created_at',

    )
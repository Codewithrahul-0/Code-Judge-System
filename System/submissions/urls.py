from django.urls import path

from .views import (
    submissions_list,
    leaderboard,
    submission_detail
)

urlpatterns = [

    path(
        '',
        submissions_list,
        name='submissions'
    ),

    path(
        'leaderboard/',
        leaderboard,
        name='leaderboard'
    ),

    path(
    '<int:id>/',
    submission_detail,
    name='submission_detail'
),

]
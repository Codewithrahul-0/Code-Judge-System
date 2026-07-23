from django.urls import path

from .views import (

    admin_dashboard,

    admin_login,

    manage_problems,

    manage_users,

    manage_submissions,

    add_problem,
    edit_problem,
    delete_problem

)

urlpatterns = [

    path(
        '',
        admin_dashboard,
        name='admin_dashboard'
    ),

    path(
        'login/',
        admin_login,
        name='admin_login'
    ),

    path(
        'problems/',
        manage_problems,
        name='manage_problems'
    ),

    path(
        'users/',
        manage_users,
        name='manage_users'
    ),

    path(
        'submissions/',
        manage_submissions,
        name='manage_submissions'
    ),

    path(
    'problems/add/',
    add_problem,
    name='add_problem'
),

path(
    'problems/edit/<int:id>/',
    edit_problem,
    name='edit_problem'
),

path(
    'problems/delete/<int:id>/',
    delete_problem,
    name='delete_problem'
),

]
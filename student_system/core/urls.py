from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [

    # Home Dashboard
    path('', views.dashboard, name='dashboard'),

    # Authentication
    path('register/', views.register, name='register'),

    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='core/auth_home.html'
        ),
        name='login'
    ),

    path(
        'logout/',
        auth_views.LogoutView.as_view(),
        name='logout'
    ),

    # Expense Tracker
    path(
        'expenses/',
        views.expense_list,
        name='expenses'
    ),

    path(
        'expenses/delete/<int:expense_id>/',
        views.delete_expense,
        name='delete_expense'
    ),

    # Secure Notes
    path(
        'notes/',
        views.notes_locker,
        name='secure_notes'
    ),

    # Study Planner
    path(
        'planner/',
        views.study_planner,
        name='study_planner'
    ),

    # Resume Matcher
    path(
        'resume/',
        views.resume_matcher,
        name='resume_matcher'
    ),

    path(
        'resume/update-skills/',
        views.update_skills,
        name='update_skills'
    ),
]
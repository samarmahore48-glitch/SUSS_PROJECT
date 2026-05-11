from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User

from .models import (
    Expense,
    SecureNote,
    StudyTask,
    ResumeProfile,
    JobMarket
)

# ---------------- REGISTER ---------------- #
# ---------------- REGISTER ---------------- #

def register(request):

    if request.method == "POST":

        form = UserCreationForm(request.POST)

        if form.is_valid():

            form.save()

            # User banne ke baad login page par bhejo
            return redirect('login')

    else:
        form = UserCreationForm()

    return render(request, 'core/register.html', {
        'form': form
    })
# ---------------- DASHBOARD ---------------- #

@login_required
def dashboard(request):

    pending_tasks = StudyTask.objects.filter(
        user=request.user,
        completed=False
    ).count()

    notes_count = SecureNote.objects.filter(
        user=request.user
    ).count()

    tasks = StudyTask.objects.filter(
        user=request.user
    ).order_by('due_date')[:5]

    context = {
        'pending_tasks': pending_tasks,
        'notes_count': notes_count,
        'tasks': tasks,
    }

    return render(request, 'core/dashboard.html', context)

# ---------------- EXPENSES ---------------- #

@login_required
def expense_list(request):

    if request.method == "POST":
        Expense.objects.create(
            user=request.user,
            title=request.POST.get('title'),
            amount=request.POST.get('amount'),
            category=request.POST.get('category')
        )

    expenses = Expense.objects.filter(
        user=request.user
    ).order_by('-date')

    total_spent = sum(float(e.amount) for e in expenses)

    return render(request, 'core/expenses.html', {
        'expenses': expenses,
        'total_spent': total_spent
    })

@login_required
def delete_expense(request, expense_id):

    expense = get_object_or_404(
        Expense,
        id=expense_id,
        user=request.user
    )

    expense.delete()

    return redirect('expenses')

@login_required
def notes_locker(request):

    if request.method == "POST":

        SecureNote.objects.create(
            user=request.user,
            title=request.POST.get('title'),
            content=request.POST.get('content'),
            pin_code=request.POST.get('pin_code')
        )

        return redirect('secure_notes')

    notes = SecureNote.objects.filter(
        user=request.user
    ).order_by('-created_at')

    return render(
        request,
        'core/notes.html',
        {'notes': notes}
    )
# ---------------- RESUME MATCHER ---------------- #

@login_required
def resume_matcher(request):

    jobs = JobMarket.objects.all()

    user_profile, created = ResumeProfile.objects.get_or_create(
        user=request.user
    )

    selected_job = None
    match_percentage = 0
    missing_skills = []
    advice = ""

    if request.method == "POST":

        job_id = request.POST.get('job_id')

        selected_job = get_object_or_404(
            JobMarket,
            id=job_id
        )

        job_skills = {
            s.strip().lower()
            for s in (selected_job.required_skills or "").split(',')
        }

        user_skills = {
            s.strip().lower()
            for s in (user_profile.skills or "").split(',')
        }

        matches = job_skills.intersection(user_skills)

        missing_skills = job_skills - user_skills

        if job_skills:
            match_percentage = round(
                (len(matches) / len(job_skills)) * 100
            )

        if match_percentage > 80:
            advice = "Excellent match!"

        elif match_percentage > 50:
            advice = "Good potential."

        else:
            advice = "Skill gap detected."

    return render(request, 'core/resume_matcher.html', {
        'jobs': jobs,
        'selected_job': selected_job,
        'user_skills': user_profile.skills,
        'percent': match_percentage,
        'missing': missing_skills,
        'advice': advice
    })

# ---------------- STUDY PLANNER ---------------- #

@login_required
def study_planner(request):

    if request.method == "POST":

        StudyTask.objects.create(
            user=request.user,
            title=request.POST.get('title'),
            subject=request.POST.get('subject'),
            due_date=request.POST.get('due_date'),
            priority=request.POST.get('priority')
        )

        return redirect('study_planner')

    tasks = StudyTask.objects.filter(
        user=request.user
    ).order_by('-priority', 'due_date')

    return render(request, 'core/study_planner.html', {
        'tasks': tasks
    })

# ---------------- UPDATE SKILLS ---------------- #

@login_required
def update_skills(request):

    if request.method == "POST":

        user_profile, created = ResumeProfile.objects.get_or_create(
            user=request.user
        )

        user_profile.skills = request.POST.get('user_skills')
        user_profile.save()

    return redirect('resume_matcher')
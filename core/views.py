from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.utils import timezone
from .models import Course, Module, Enrollment, ModuleProgress, Review, DemoRequest, Project, StudentProfile


def home(request):
    courses = Course.objects.filter(is_active=True)[:6]
    reviews = Review.objects.filter(is_approved=True)[:6]
    projects = Project.objects.filter(is_active=True)[:4]
    return render(request, 'core/home.html', {
        'courses': courses, 'reviews': reviews, 'projects': projects
    })


def courses_list(request):
    courses = Course.objects.filter(is_active=True)
    course_type = request.GET.get('type', '')
    level = request.GET.get('level', '')
    if course_type:
        courses = courses.filter(course_type=course_type)
    if level:
        courses = courses.filter(level=level)
    return render(request, 'core/courses.html', {'courses': courses, 'course_type': course_type, 'level': level})


def course_detail(request, slug):
    course = get_object_or_404(Course, slug=slug, is_active=True)
    modules = course.modules.filter(is_active=True)
    enrollment = None
    completed_modules = []
    if request.user.is_authenticated:
        enrollment = Enrollment.objects.filter(student=request.user, course=course).first()
        if enrollment and enrollment.status == 'approved':
            completed_modules = ModuleProgress.objects.filter(
                student=request.user, module__course=course, completed=True
            ).values_list('module_id', flat=True)
    reviews = course.reviews.filter(is_approved=True)
    return render(request, 'core/course_detail.html', {
        'course': course, 'modules': modules, 'enrollment': enrollment,
        'completed_modules': list(completed_modules), 'reviews': reviews
    })


@login_required
def module_detail(request, slug, module_id):
    course = get_object_or_404(Course, slug=slug)
    module = get_object_or_404(Module, id=module_id, course=course)
    enrollment = get_object_or_404(Enrollment, student=request.user, course=course, status='approved')
    modules = course.modules.filter(is_active=True)
    progress, _ = ModuleProgress.objects.get_or_create(student=request.user, module=module)
    completed_modules = ModuleProgress.objects.filter(
        student=request.user, module__course=course, completed=True
    ).values_list('module_id', flat=True)
    return render(request, 'core/module_detail.html', {
        'course': course, 'module': module, 'modules': modules,
        'progress': progress, 'completed_modules': list(completed_modules),
        'youtube_embed': module.get_youtube_embed()
    })


@login_required
def enroll_course(request, slug):
    course = get_object_or_404(Course, slug=slug)
    existing = Enrollment.objects.filter(student=request.user, course=course).first()
    if existing:
        messages.info(request, f'You already have a {existing.status} enrollment for this course.')
    else:
        Enrollment.objects.create(student=request.user, course=course)
        messages.success(request, 'Enrollment request submitted! Admin will approve shortly.')
    return redirect('course_detail', slug=slug)


@login_required
def mark_complete(request, module_id):
    module = get_object_or_404(Module, id=module_id)
    enrollment = get_object_or_404(Enrollment, student=request.user, course=module.course, status='approved')
    progress, created = ModuleProgress.objects.get_or_create(student=request.user, module=module)
    progress.completed = True
    progress.completed_at = timezone.now()
    progress.save()
    messages.success(request, 'Module marked as complete!')
    return redirect('module_detail', slug=module.course.slug, module_id=module.id)


def reviews(request):
    reviews_list = Review.objects.filter(is_approved=True)
    return render(request, 'core/reviews.html', {'reviews': reviews_list})


@login_required
def add_review(request):
    if request.method == 'POST':
        course_id = request.POST.get('course')
        course = Course.objects.filter(id=course_id).first() if course_id else None
        Review.objects.create(
            student=request.user,
            course=course,
            rating=request.POST.get('rating', 5),
            title=request.POST.get('title', ''),
            comment=request.POST.get('comment', ''),
            student_role=request.POST.get('role', 'Student'),
        )
        messages.success(request, 'Review submitted! It will appear after approval.')
        return redirect('reviews')
    courses = Course.objects.filter(is_active=True)
    return render(request, 'core/add_review.html', {'courses': courses})


def projects(request):
    projects_list = Project.objects.filter(is_active=True)
    return render(request, 'core/projects.html', {'projects': projects_list})


def about(request):
    return render(request, 'core/about.html')


def demo_request(request):
    if request.method == 'POST':
        DemoRequest.objects.create(
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone'),
            course=request.POST.get('course'),
            demo_timing=request.POST.get('demo_timing'),
            mode=request.POST.get('mode', 'online'),
            message=request.POST.get('message', ''),
        )
        wa_msg = f"Demo Request: Name={request.POST.get('name')}, Course={request.POST.get('course')}, Phone={request.POST.get('phone')}, Time={request.POST.get('demo_timing')}, Mode={request.POST.get('mode')}"
        messages.success(request, 'Demo request submitted! We will contact you shortly on WhatsApp.')
        return redirect('home')
    courses = Course.objects.filter(is_active=True)
    return render(request, 'core/demo_request.html', {'courses': courses})


def register(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')
        first_name = request.POST.get('first_name', '')
        last_name = request.POST.get('last_name', '')
        phone = request.POST.get('phone', '')

        if password1 != password2:
            messages.error(request, 'Passwords do not match.')
            return render(request, 'core/register.html')
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already taken.')
            return render(request, 'core/register.html')
        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already registered.')
            return render(request, 'core/register.html')

        user = User.objects.create_user(username=username, email=email, password=password1,
                                         first_name=first_name, last_name=last_name)
        StudentProfile.objects.create(user=user, phone=phone)
        login(request, user)
        messages.success(request, f'Welcome to RamSirDeviX, {first_name or username}!')
        return redirect('dashboard')
    return render(request, 'core/register.html')


def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect(request.GET.get('next', 'dashboard'))
        messages.error(request, 'Invalid username or password.')
    return render(request, 'core/login.html')


def logout_view(request):
    logout(request)
    return redirect('home')


@login_required
def dashboard(request):
    enrollments = Enrollment.objects.filter(student=request.user).select_related('course')
    approved = [e for e in enrollments if e.status == 'approved']
    course_progress = []
    for enrollment in approved:
        total = enrollment.course.modules.filter(is_active=True).count()
        done = ModuleProgress.objects.filter(student=request.user, module__course=enrollment.course, completed=True).count()
        pct = int((done / total * 100) if total else 0)
        course_progress.append({'enrollment': enrollment, 'total': total, 'done': done, 'pct': pct})
    return render(request, 'core/dashboard.html', {
        'enrollments': enrollments, 'course_progress': course_progress
    })


@login_required
def profile(request):
    profile, _ = StudentProfile.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        request.user.first_name = request.POST.get('first_name', '')
        request.user.last_name = request.POST.get('last_name', '')
        request.user.email = request.POST.get('email', '')
        request.user.save()
        profile.phone = request.POST.get('phone', '')
        profile.city = request.POST.get('city', '')
        profile.bio = request.POST.get('bio', '')
        if request.FILES.get('avatar'):
            profile.avatar = request.FILES['avatar']
        profile.save()
        messages.success(request, 'Profile updated successfully!')
        return redirect('profile')
    return render(request, 'core/profile.html', {'profile': profile})

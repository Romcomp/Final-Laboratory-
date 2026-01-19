from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Announcement, Event, Profile, ServiceForm, Department, Feedback
from .forms import ProfileForm, UserForm, ServiceFormUploadForm, FeedbackForm, StudentCreationForm, EventCreationForm, AnnouncementCreationForm

def home(request):
    sort_order = request.GET.get('sort', 'newest') # default to newest for announcements

    if sort_order == 'oldest':
        announcements = Announcement.objects.all().order_by('date')[:5]
        events = Event.objects.all().order_by('date', 'time')[:5] # Ascending (Soonest)
    else: # newest
        announcements = Announcement.objects.all().order_by('-date')[:5]
        events = Event.objects.all().order_by('-date', '-time')[:5] # Descending (Furthest)

    # Note: For upcoming events, 'Oldest' (Ascending) usually makes more sense as default ("Soonest"),
    # but 'Newest' (Descending) is the standard "Newest First" sort.
    # We will let the template provide the links.
    
    return render(request, 'core/home.html', {
        'announcements': announcements,
        'events': events,
        'current_sort': sort_order
    })

@login_required
def profile_view(request):
    user = request.user

    try:
        profile = user.profile
    except Profile.DoesNotExist:
        profile = Profile.objects.create(user=user)

    if request.method == 'POST':
        u_form = UserForm(request.POST, instance=user)
        p_form = ProfileForm(request.POST, request.FILES, instance=profile)
        if u_form.is_valid() and p_form.is_valid():
            u_form.save()
            p_form.save()
            messages.success(request, 'Your profile has been updated!')
            return redirect('profile')
    else:
        u_form = UserForm(instance=user)
        p_form = ProfileForm(instance=profile)

    return render(request, 'core/profile.html', {
        'u_form': u_form,
        'p_form': p_form,
        'user_obj': user # Avoid conflict with user var
    })

def service_forms(request):
    departments = Department.objects.all()
    department_id = request.GET.get('department_id')
    
    forms_list = ServiceForm.objects.all().order_by('-uploaded_at')

    if department_id:
        if department_id == 'general':
            forms_list = forms_list.filter(department__isnull=True)
        else:
            forms_list = forms_list.filter(department_id=department_id)

    if request.method == 'POST':
        if not request.user.is_staff:
            messages.error(request, 'Only staff members can upload forms.')
            return redirect('services')
            
        form = ServiceFormUploadForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Form uploaded successfully!')
            return redirect('services')
    else:
        form = ServiceFormUploadForm()
    
    return render(request, 'core/service_forms.html', {
        'forms_list': forms_list, 
        'form': form, 
        'departments': departments,
        'selected_dept': department_id
    })

@login_required
def delete_service_form(request, pk):
    if not request.user.is_staff:
        messages.error(request, 'Only staff members can delete forms.')
        return redirect('services')
    
    form_obj = get_object_or_404(ServiceForm, pk=pk)
    if request.method == 'POST':
        form_obj.delete()
        messages.success(request, 'Form deleted successfully!')
    
    return redirect('services')

def submit_feedback(request):
    if request.user.is_staff:
        # Staff sees list of feedbacks
        departments = Department.objects.all()
        department_id = request.GET.get('department_id')
        
        feedbacks = Feedback.objects.all().order_by('-submitted_at')
        
        if department_id:
            feedbacks = feedbacks.filter(department_id=department_id)
            
        return render(request, 'core/feedback.html', {'feedbacks': feedbacks, 'departments': departments, 'selected_dept_id': int(department_id) if department_id else None})
    else:
        # Students see submission form
        if request.method == 'POST':
            form = FeedbackForm(request.POST)
            if form.is_valid():
                form.save()
                messages.success(request, 'Feedback submitted!')
                return redirect('home')
        else:
            form = FeedbackForm()
        return render(request, 'core/feedback.html', {'form': form})

@login_required
def delete_feedback(request, pk):
    if not request.user.is_staff:
        messages.error(request, 'Only staff members can delete feedback.')
        return redirect('feedback')
    
    feedback = get_object_or_404(Feedback, pk=pk)
    if request.method == 'POST':
        feedback.delete()
        messages.success(request, 'Feedback deleted successfully!')
    
    return redirect('feedback')

def department_list(request):
    departments = Department.objects.all()
    return render(request, 'core/departments.html', {'departments': departments})

def department_detail(request, pk):
    department = get_object_or_404(Department, pk=pk)
    # Filter upcoming events: date >= today
    from datetime import date
    
    sort_order = request.GET.get('sort', 'newest')

    if sort_order == 'oldest':
        upcoming_events = Event.objects.filter(department=department, date__gte=date.today()).order_by('date', 'time')
        announcements = Announcement.objects.filter(department=department).order_by('date')
    else: # newest
        upcoming_events = Event.objects.filter(department=department, date__gte=date.today()).order_by('-date', '-time')
        announcements = Announcement.objects.filter(department=department).order_by('-date')

    return render(request, 'core/department_detail.html', {
        'department': department, 
        'events': upcoming_events, 
        'announcements': announcements,
        'current_sort': sort_order
    })

@login_required
def admin_add_student(request):
    if not request.user.is_staff:
        messages.error(request, 'Only staff members can access this page.')
        return redirect('home')

    if request.method == 'POST':
        form = StudentCreationForm(request.POST)
        if form.is_valid():
            from django.contrib.auth.models import User
            try:
                # Use email as username
                email = form.cleaned_data['email']
                user = User.objects.create_user(
                    username=email,
                    email=email,
                    password=form.cleaned_data['password'],
                    first_name=form.cleaned_data['first_name'],
                    last_name=form.cleaned_data['last_name']
                )
                Profile.objects.create(
                    user=user,
                    phone=form.cleaned_data['phone'],
                    address=form.cleaned_data['address']
                )
                messages.success(request, f'Student {user.username} created successfully!')
                return redirect('admin_add_student')
            except Exception as e:
                messages.error(request, f'Error creating user: {e}')
    else:
        form = StudentCreationForm()
    
    return render(request, 'core/admin_add_student.html', {'form': form})

@login_required
def add_event(request):
    if not request.user.is_staff or not request.user.profile.department:
        messages.error(request, 'You must be a staff member assigned to a department to add events.')
        return redirect('departments')
    
    if request.method == 'POST':
        form = EventCreationForm(request.POST, request.FILES)
        if form.is_valid():
            event = form.save(commit=False)
            event.department = request.user.profile.department
            event.save()
            messages.success(request, 'Event added successfully!')
            return redirect('department_detail', pk=request.user.profile.department.pk)
    else:
        form = EventCreationForm()
    
    return render(request, 'core/add_event.html', {'form': form})

@login_required
def add_announcement(request):
    if not request.user.is_staff or not request.user.profile.department:
        messages.error(request, 'You must be a staff member assigned to a department to add announcements.')
        return redirect('departments')
    
    if request.method == 'POST':
        form = AnnouncementCreationForm(request.POST, request.FILES)
        if form.is_valid():
            announcement = form.save(commit=False)
            announcement.department = request.user.profile.department
            announcement.save()
            messages.success(request, 'Announcement added successfully!')
            return redirect('department_detail', pk=request.user.profile.department.pk)
    else:
        form = AnnouncementCreationForm()
    
    return render(request, 'core/add_announcement.html', {'form': form})

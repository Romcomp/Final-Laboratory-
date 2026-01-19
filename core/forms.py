from django import forms
from .models import Profile, ServiceForm, Feedback

class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['phone', 'address', 'avatar']
        widgets = {
            'phone': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Phone Number'}),
            'address': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Address'}),
            'avatar': forms.FileInput(attrs={'class': 'file-input'}),
        }

class UserForm(forms.ModelForm):
    class Meta:
        from django.contrib.auth.models import User
        model = User
        fields = ['first_name', 'last_name', 'email']
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'First Name'}),
            'last_name': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Last Name'}),
            'email': forms.EmailInput(attrs={'class': 'form-input', 'placeholder': 'Email'}),
        }

class ServiceFormUploadForm(forms.ModelForm):
    class Meta:
        model = ServiceForm
        fields = ['title', 'department', 'file', 'description']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Document Title'}),
            'department': forms.Select(attrs={'class': 'form-input'}),
            'description': forms.Textarea(attrs={'class': 'form-input', 'placeholder': 'Description', 'rows': 3}),
            'file': forms.FileInput(attrs={'class': 'file-input'}),
        }

class FeedbackForm(forms.ModelForm):
    class Meta:
        model = Feedback
        fields = ['department', 'sender_name', 'email', 'message']
        widgets = {
            'department': forms.Select(attrs={'class': 'form-input'}),
            'sender_name': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Your Name'}),
            'email': forms.EmailInput(attrs={'class': 'form-input', 'placeholder': 'Your Email'}),
            'message': forms.Textarea(attrs={'class': 'form-input', 'placeholder': 'Your Complaint', 'rows': 4}),
        }

class StudentCreationForm(forms.Form):
    email = forms.EmailField(widget=forms.EmailInput(attrs={'class': 'form-input', 'placeholder': 'Email'}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-input', 'placeholder': 'Password'}))
    first_name = forms.CharField(max_length=30, required=False, widget=forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'First Name'}))
    last_name = forms.CharField(max_length=150, required=False, widget=forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Last Name'}))
    phone = forms.CharField(max_length=20, required=False, widget=forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Phone'}))
    address = forms.CharField(max_length=255, required=False, widget=forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Address'}))

class EventCreationForm(forms.ModelForm):
    class Meta:
        from .models import Event
        model = Event
        fields = ['title', 'date', 'time', 'venue', 'eventtype', 'image']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Event Title'}),
            'date': forms.DateInput(attrs={'class': 'form-input', 'type': 'date'}),
            'time': forms.TimeInput(attrs={'class': 'form-input', 'type': 'time'}),
            'venue': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Venue'}),
            'eventtype': forms.Select(attrs={'class': 'form-input'}),
            'image': forms.FileInput(attrs={'class': 'file-input'}),
        }

class AnnouncementCreationForm(forms.ModelForm):
    class Meta:
        from .models import Announcement
        model = Announcement
        fields = ['title', 'content', 'urgency', 'image']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Announcement Title'}),
            'content': forms.Textarea(attrs={'class': 'form-input', 'placeholder': 'Content', 'rows': 4}),
            'urgency': forms.Select(attrs={'class': 'form-input'}),
            'image': forms.FileInput(attrs={'class': 'file-input'}),
        }


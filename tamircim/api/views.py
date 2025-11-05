from django.shortcuts import render, get_object_or_404
from django.views.generic import CreateView, ListView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import reverse_lazy
from .models import User, Category, Job
from .forms import CustomUserCreationForm, JobForm

class HomeView(ListView):
    model = Category
    template_name = 'home.html'
    context_object_name = 'categories'

class ProfileView(LoginRequiredMixin, DetailView):
    model = User
    template_name = 'profile.html'
    context_object_name = 'profile_user'

    def get_object(self, queryset=None):
        return self.request.user

class JobCreateView(LoginRequiredMixin, CreateView):
    model = Job
    form_class = JobForm
    template_name = 'job_form.html'
    success_url = reverse_lazy('home')

    def form_valid(self, form):
        form.instance.user = self.request.user
        category = get_object_or_404(Category, pk=self.kwargs['category_id'])
        form.instance.category = category
        return super().form_valid(form)

class RegisterView(CreateView):
    model = User
    form_class = CustomUserCreationForm
    template_name = 'register.html'
    success_url = reverse_lazy('login')

class UserLoginView(LoginView):
    template_name = 'login.html'
    next_page = reverse_lazy('home')

class UserLogoutView(LogoutView):
    next_page = reverse_lazy('home')

from django.shortcuts import render, redirect, HttpResponse
from django.contrib.auth.models import Group
from users.forms import CustomRegisterForm, AssignRoleForm, CreateGroupForm, CustomPasswordChangeForm, CustomPasswordResetForm, CustomPasswordResetConfirmForm, EditProfileForm
from django.contrib import messages
from django.contrib.auth import login
from users.forms import LoginForm
from django.contrib.auth.tokens import default_token_generator
from django.contrib.auth.decorators import user_passes_test
from django.db.models import Prefetch
from django.contrib.auth.views import LoginView, LogoutView
from django.views.generic import TemplateView, ListView
from django.contrib.auth.views import  PasswordChangeView, PasswordResetView, PasswordResetConfirmView
from django.urls import reverse_lazy
from django.views.generic import UpdateView, CreateView
from users.models import CustomUser
from django.contrib.auth import get_user_model
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin


User = get_user_model()

class EditProfileView(UpdateView):
    model = CustomUser
    form_class = EditProfileForm
    template_name = 'accounts/update_profile.html'
    context_object_name = 'form'

    def get_object(self):
        return self.request.user

    def form_valid(self, form):
        form.save()
        return redirect('profile')


def is_admin(user):
    return user.groups.filter(name='Admin').exists()

def register(request):
    form = CustomRegisterForm()
    if request.method == "POST":
        form = CustomRegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data.get('password1'))
            user.is_active = False
            user.save()
            messages.success(request, 'A confirmation mail has been sent. Please check your email.')
            return redirect('register')
    return render(request, 'registration/register.html', {'form': form})

def log_in(request):
    form = LoginForm()
    if request.method == "POST":
        form = LoginForm(data=request.POST)
        user = form.get_user()
        if form.is_valid():
            login(request, user)
            return redirect('home')
    return render(request, 'registration/login.html', {'form': form})


class CustomLoginView(LoginView):
    form_class = LoginForm

    def get_success_url(self):
        next_url = self.request.GET.get('next')
        return next_url if next_url  else super().get_success_url()

    
class LogOutView(LoginRequiredMixin, LogoutView):
    login_url = 'log-in'
    def post(self, request, *args, **kwargs):
        return super().post(request, *args, **kwargs)


def activate_user(request, user_id, token):
    try:
        user = User.objects.get(id=user_id)
        if default_token_generator.check_token(user, token):
            user.is_active = True
            user.save()
            return redirect('log-in')
        else:
            return HttpResponse('Invalid Id or token')
    except User.DoesNotExist:
        return HttpResponse('User not found')


@user_passes_test(is_admin, login_url='no-permission')
def admin_dashboard(request):
    users = User.objects.prefetch_related(
        Prefetch('groups', queryset=Group.objects.all(), to_attr='all_groups')
    ).all()

    for user in users:
        if user.all_groups:
            user.group_name = user.all_groups[0].name
        else:
            user.group_name = 'No group assigned'
    return render(request, 'admin/dashboard.html', {'users': users}) 
    

class AssignRoleView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = CustomUser
    form_class = AssignRoleForm
    template_name = 'admin/assigned_role.html'
    login_url = 'log-in'
    permission_required = 'users.change_role'
    pk_url_kwarg = 'user_id'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form'] = self.get_form()

    def get(self, request, *args, **kwargs):
        form = AssignRoleForm()
        user = self.request.user
        return render(request, self.template_name, {'form':form})
    
    def post(self, request, *args, **kwargs):
        form = AssignRoleForm(request.POST)
        user = self.request.user
        if form.is_valid():
            role = form.cleaned_data.get('role')
            user.groups.clear()
            user.groups.add(role)
            messages.success(request, f'User {user.username} has been assigned to {role.name} role.')
            return redirect('admin-dashboard')


class CreateGroupView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    permission_required = 'users.add_group'
    form_class = CreateGroupForm
    template_name = 'admin/create_group.html'
    success_url = reverse_lazy('group-list')
    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, f'A group named {self.object.name} has been created Successfully')
        return response
    

class GroupListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    permission_required = 'users.view_group'
    login_url = 'log-in'
    context_object_name = 'groups'
    template_name = 'admin/group_list.html'
    model = Group
    def get_queryset(self):
        queryset = Group.objects.prefetch_related('permissions').all()
        return queryset


class ProfileView(TemplateView):
    template_name = 'accounts/profile.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user
        context['username'] = user.username
        context['email'] = user.email
        context['name'] = user.get_full_name()
        context['member_since'] = user.date_joined
        context['last_login'] = user.last_login
        context['bio'] = user.bio
        context['profile_image'] = user.profile_image
        return context

class ChangePassword(PasswordChangeView):
    template_name = 'accounts/password_change.html'
    form_class = CustomPasswordChangeForm


class CustomPasswordResetView(PasswordResetView):
    form_class = CustomPasswordResetForm
    template_name = 'registration/reset_password.html'
    success_url = reverse_lazy('log-in')
    html_email_template_name = 'registration/reset_email.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['protocol'] = 'https' if self.request.is_secure() else 'http'
        context['domain'] = self.request.get_host()
        return context

    def form_valid(self, form):
        messages.success(self.request, 'A Reset email has been sent. Please check your email')
        return super().form_valid(form)
    

class CustomPasswordResetConfirmView(PasswordResetConfirmView):
    form_class = CustomPasswordResetConfirmForm
    template_name = 'registration/reset_password.html'
    success_url = reverse_lazy('log-in')

    def form_valid(self, form):
        messages.success(self.request, 'Password reset successfully')
        return super().form_valid(form)
    

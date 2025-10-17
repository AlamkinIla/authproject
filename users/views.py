from django.shortcuts import render
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import UpdateView
from django.urls import reverse_lazy
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import Group
from django.shortcuts import redirect
from .models import Profile
from .forms import ProfileForm

class ProfileUpdateView(LoginRequiredMixin, UpdateView):
    model = Profile
    form_class = ProfileForm
    template_name = 'users/profile_update.html'
    success_url = reverse_lazy('profile')
    login_url = '/accounts/login/'

    def get_object(self, queryset=None):
        return self.request.user.profile

@login_required
def become_author(request):
    authors_group, _ = Group.objects.get_or_create(name='authors')
    request.user.groups.add(authors_group)
    return redirect('/')

# Create your views here.

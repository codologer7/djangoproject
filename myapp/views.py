from django.shortcuts import render, redirect, get_object_or_404
from .models import Member
from .forms import MemberForm


def home(request):
    members = Member.objects.all()
    return render(request, 'myapp/home.html', {'members': members})


def contact(request):
    return render(request, "myapp/contact.html")


def about(request):
    return render(request, "myapp/about.html")


def add_member(request):
    if request.method == 'POST':
        form = MemberForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = MemberForm()
    return render(request, 'myapp/member_form.html', {'form': form, 'title': 'Add Member'})


def edit_member(request, id):
    member = get_object_or_404(Member, id=id)
    if request.method == 'POST':
        form = MemberForm(request.POST, instance=member)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = MemberForm(instance=member)
    return render(request, 'myapp/member_form.html', {'form': form, 'title': 'Edit Member'})


def member_detail(request, id):
    member = get_object_or_404(Member, id=id)
    return render(request, 'myapp/member_detail.html', {'member': member})


def delete_member(request, id):
    member = get_object_or_404(Member, id=id)

    if request.method == 'POST':
        member.delete()
        return redirect('home')

    return render(request, 'myapp/delete.html', {'member': member})
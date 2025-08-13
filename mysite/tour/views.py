from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, redirect, get_object_or_404
from . models import Category, Photo
from .forms import PhotoForm, Photo
from .forms import ReviewForm

def index(request):
    category = Category.objects.all()
    return render(request,
                  'tour/index.html',
                  {"category": category})

def category_list(request):
    category = Category.objects.all()
    return render(request, 'tour/categories.html', {'category':category})

from .models import Category, Photo

def category_gallery(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    photos = Photo.objects.filter(category=category)
    form = PhotoForm()
    return render(request,
                  'tour/contest-details.html',
                  {'category': category,
                   'photos': photos,
                   'form': form
                   })

@login_required(login_url='login')
def add_photo_to_category(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    if request.method == 'POST':
        form = PhotoForm(request.POST, request.FILES)
        if form.is_valid():
            new_photo = form.save(commit=False)
            new_photo.category = category
            new_photo.author = request.user.username
            new_photo.save()


    return redirect('category_gallery',
                    category_id = category_id)

def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request,
                  'tour/signup.html',
                  {'form': form})

























def add_review(request):
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('review_success')
    else:
        form = ReviewForm()
    return render(request, 'add_review.html', {'form': form})

def review_success(request):
    return render(request, 'review_success.html')



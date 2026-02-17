# Create your views here.
from django.shortcuts import render
from .models import Article

def home(request):
    articles = Article.objects.filter(is_published=True).order_by('-created_at')[:5]
    return render(request, 'blog/home.html', {'articles': articles})

def articles_list(request):
    articles = Article.objects.filter(is_published=True)
    return render(request, 'blog/articles.html', {'articles': articles})

def about(request):
    return render(request, 'blog/about.html')

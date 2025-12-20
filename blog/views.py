from django.shortcuts import render
from django.views.generic import ListView
from .models import Post
from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_page



class PostList(ListView):
    model = Post
    template_name = 'blog/list.html'
    context_object_name = 'posts'
    paginate_by = 10 
    
from django.views.generic import ListView, DetailView
from .models import Post, Category, Tag
from django.shortcuts import get_object_or_404

class PostList(ListView):
    model = Post
    template_name = 'blog/list.html'
    context_object_name = 'posts'
    paginate_by = 10  # Built-in pagination!

    def get_queryset(self):
        # Start with all posts
        queryset = super().get_queryset().order_by('-created_at')
        
        # Check if we are filtering by category or tag via URL kwargs
        category_slug = self.kwargs.get('category_slug')
        tag_slug = self.kwargs.get('tag_slug')

        if category_slug:
            queryset = queryset.filter(category__slug=category_slug)
        if tag_slug:
            queryset = queryset.filter(tags__slug=tag_slug)
            
        return queryset

    def get_context_data(self, **kwargs):
        # This sends extra data (like the sidebar lists) to the template
        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.all()
        context['tags'] = Tag.objects.all()
        return context



@method_decorator(cache_page(60 * 15), name='dispatch')
class BlogDetailView(DetailView):
    model = Post
    template_name = 'blog/detail.html'
    context_object_name = 'post'

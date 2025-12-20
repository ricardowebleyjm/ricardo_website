from django.contrib import admin
from .models import Post, Category, Tag

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    # What columns show up in the list view
    list_display = ('title', 'category', 'created_at')
    # Automatic slug generation
    prepopulated_fields = {'slug': ('title',)}
    # Sidebar filters
    list_filter = ('category', 'created_at', 'tags')
    # Search bar
    search_fields = ('title', 'content')
    # Better interface for selecting many-to-many tags
    filter_horizontal = ('tags',)

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('name',)}
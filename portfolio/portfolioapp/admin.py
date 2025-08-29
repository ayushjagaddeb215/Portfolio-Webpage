from django.contrib import admin
from .models import Contact

# @admin.register(Contact)
# class ContactAdmin(admin.ModelAdmin):
#     list_display = ('name', 'email', 'subject', 'message')  # Columns to display in the admin panel
#     search_fields = ('name', 'email', 'subject')  # Add search functionality
    
admin.site.register(Contact)
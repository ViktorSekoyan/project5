from django.contrib import admin
from .models import (
    Indexform,ContactIndexform,Contactform,Aboutindex,ContactIndex,Productindex,ProductsingleIndex,Indexindex
)
# Register your models here.

class IndexAdmin(admin.ModelAdmin):
    list_display = ['name','email','submitted_at']
    readonly_fields = ['name','email','submitted_at']

class ContactAdmin(admin.ModelAdmin):
    list_display = ['name','email','message','submitted_at']
    readonly_fields = ['name','email','message','submitted_at']

class ContactIndexAdmin(admin.ModelAdmin):
    list_display = ['cname','cemail','submitted_at']
    readonly_fields = ['cname','cemail','submitted_at']

admin.site.register(Indexform, IndexAdmin)
admin.site.register(Contactform, ContactAdmin)
admin.site.register(ContactIndexform, ContactIndexAdmin)
admin.site.register(Aboutindex)
admin.site.register(ContactIndex)
admin.site.register(Productindex)
admin.site.register(ProductsingleIndex)
admin.site.register(Indexindex)
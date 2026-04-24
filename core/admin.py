from django.contrib import admin
from django.contrib.auth.models import User
from django.contrib.auth.admin import UserAdmin
from .models import StudentProfile, Course, Module, Enrollment, ModuleProgress, Review, DemoRequest, Project


class StudentProfileInline(admin.StackedInline):
    model = StudentProfile
    can_delete = False
    verbose_name_plural = 'Student Profile'


class CustomUserAdmin(UserAdmin):
    inlines = (StudentProfileInline,)
    list_display = ['username', 'email', 'first_name', 'last_name', 'is_staff', 'date_joined']


admin.site.unregister(User)
admin.site.register(User, CustomUserAdmin)


class ModuleInline(admin.StackedInline):
    model = Module
    extra = 1


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['title', 'course_type', 'level', 'duration', 'is_active', 'order']
    list_editable = ['is_active', 'order', 'course_type']
    list_filter = ['course_type', 'level', 'is_active']
    search_fields = ['title', 'description']
    prepopulated_fields = {'slug': ('title',)}
    inlines = [ModuleInline]


@admin.register(Module)
class ModuleAdmin(admin.ModelAdmin):
    list_display = ['title', 'course', 'order', 'duration', 'is_active']
    list_editable = ['order', 'is_active']
    list_filter = ['course', 'is_active']
    search_fields = ['title', 'content']


@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ['student', 'course', 'status', 'enrolled_at', 'approved_at']
    list_editable = ['status']
    list_filter = ['status', 'course']
    search_fields = ['student__username', 'course__title']
    actions = ['approve_enrollments', 'reject_enrollments']

    def approve_enrollments(self, request, queryset):
        from django.utils import timezone
        queryset.update(status='approved', approved_at=timezone.now())
        self.message_user(request, f"{queryset.count()} enrollments approved.")
    approve_enrollments.short_description = "Approve selected enrollments"

    def reject_enrollments(self, request, queryset):
        queryset.update(status='rejected')
        self.message_user(request, f"{queryset.count()} enrollments rejected.")
    reject_enrollments.short_description = "Reject selected enrollments"


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['student', 'course', 'rating', 'is_approved', 'created_at']
    list_editable = ['is_approved']
    list_filter = ['is_approved', 'rating']
    search_fields = ['student__username', 'comment']


@admin.register(DemoRequest)
class DemoRequestAdmin(admin.ModelAdmin):
    list_display = ['name', 'phone', 'course', 'mode', 'demo_timing', 'is_contacted', 'created_at']
    list_editable = ['is_contacted']
    list_filter = ['mode', 'is_contacted']
    search_fields = ['name', 'email', 'phone']


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'tech_stack', 'order', 'is_active']
    list_editable = ['order', 'is_active']


@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'phone', 'city', 'created_at']
    search_fields = ['user__username', 'phone']

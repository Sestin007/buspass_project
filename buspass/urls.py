from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('apply-pass/', views.apply_pass, name='apply_pass'),
    path('my-passes/', views.my_passes, name='my_passes'),
    path('download-pass/<int:id>/', views.download_pass, name='download_pass'),
    path('pay/<int:id>/', views.pay_pass, name='pay_pass'),

    # 🔥 ADMIN URLS
path('admin-login/', views.admin_login, name='admin_login'),
path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),

# ✅ NEW PAGES
path('pending-requests/', views.pending_requests, name='pending_requests'),
path('approved-passes/', views.approved_passes, name='approved_passes'),

# ✅ ACTIONS
path('approve-pass/<int:id>/', views.approve_pass, name='approve_pass'),
path('reject-pass/<int:id>/', views.reject_pass, name='reject_pass'),

# ✅ LOGOUT
path('admin-logout/', views.admin_logout, name='admin_logout'),

    # 🔥 STUDENT MANAGEMENT
    path('add-student/', views.add_student, name='add_student'),
    path('view-students/', views.view_students, name='view_students'),
    path('delete-student/<int:id>/', views.delete_student, name='delete_student'),

    # 🔥 ROUTE MANAGEMENT
    path('add-route/', views.add_route, name='add_route'),
    path('view-routes/', views.view_routes, name='view_routes'),
    path('delete-route/<int:id>/', views.delete_route, name='delete_route'),
]
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from .models import Route, BusPass, StudentVerification, AdminUser
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from reportlab.pdfgen import canvas


def home(request):
    return render(request, 'home.html')


# 🔥 REGISTER (WITH STUDENT VERIFICATION)
def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        register_number = request.POST['register_number']
        phone = request.POST['phone']

        try:
            student = StudentVerification.objects.get(
                register_number=register_number,
                phone=phone
            )
        except StudentVerification.DoesNotExist:
            return render(request, 'register.html', {
                'error': 'Invalid Register Number or Phone'
            })

        User.objects.create_user(username=username, password=password)
        return redirect('login')

    return render(request, 'register.html')


# 🔥 USER LOGIN
def user_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('apply_pass')

    return render(request, 'login.html')


# 🔥 USER LOGOUT
def user_logout(request):
    logout(request)
    return redirect('login')


# 🔥 APPLY PASS
@login_required
def apply_pass(request):
    routes = Route.objects.all()

    if request.method == 'POST':
        route_id = request.POST['route']
        start_date = request.POST['start_date']
        end_date = request.POST['end_date']
        register_number = request.POST['register_number']

        route = Route.objects.get(id=route_id)

        try:
            student = StudentVerification.objects.get(register_number=register_number)
        except StudentVerification.DoesNotExist:
            return render(request, 'apply_pass.html', {
                'routes': routes,
                'error': 'Invalid Register Number'
            })

        BusPass.objects.create(
            user=request.user,
            student=student,
            route=route,
            start_date=start_date,
            end_date=end_date,
            status='Pending'
        )

        return redirect('my_passes')

    return render(request, 'apply_pass.html', {'routes': routes})


# 🔥 VIEW PASSES
@login_required
def my_passes(request):
    passes = BusPass.objects.filter(user=request.user)
    return render(request, 'my_passes.html', {'passes': passes})


# ===========================
# 🔥 ADMIN SECTION
# ===========================

from django.shortcuts import render, redirect
from .models import BusPass, AdminUser


def admin_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        try:
            admin = AdminUser.objects.get(username=username, password=password)
            request.session['admin_id'] = admin.id
            return redirect('admin_dashboard')
        except AdminUser.DoesNotExist:
            return render(request, 'admin_login.html', {'error': 'Invalid credentials'})

    return render(request, 'admin_login.html')


# ✅ DASHBOARD (ONLY COUNTS)
def admin_dashboard(request):
    if not request.session.get('admin_id'):
        return redirect('admin_login')

    pending_count = BusPass.objects.filter(status='Paid').count()
    approved_count = BusPass.objects.filter(status='Approved').count()

    return render(request, 'admin_dashboard.html', {
        'pending_count': pending_count,
        'approved_count': approved_count
    })


# ✅ PENDING REQUESTS PAGE
def pending_requests(request):
    if not request.session.get('admin_id'):
        return redirect('admin_login')

    pending = BusPass.objects.filter(status='Paid')

    return render(request, 'pending_requests.html', {
        'pending': pending
    })


# ✅ APPROVED PASSES PAGE
def approved_passes(request):
    if not request.session.get('admin_id'):
        return redirect('admin_login')

    approved = BusPass.objects.filter(status='Approved')

    return render(request, 'approved_passes.html', {
        'approved': approved
    })


# ✅ APPROVE
def approve_pass(request, id):
    if not request.session.get('admin_id'):
        return redirect('admin_login')

    bus_pass = BusPass.objects.get(id=id)
    bus_pass.status = 'Approved'
    bus_pass.pass_id = "PASS-" + str(bus_pass.id)
    bus_pass.save()

    return redirect('pending_requests')   # 🔥 redirect to pending page


# ✅ REJECT
def reject_pass(request, id):
    if not request.session.get('admin_id'):
        return redirect('admin_login')

    bus_pass = BusPass.objects.get(id=id)
    bus_pass.status = 'Rejected'
    bus_pass.save()

    return redirect('pending_requests')   # 🔥 redirect to pending page


# ✅ LOGOUT
def admin_logout(request):
    if request.session.get('admin_id'):
        del request.session['admin_id']

    return redirect('admin_login')


# ===========================
# 🔥 STUDENT MANAGEMENT
# ===========================

def add_student(request):
    if not request.session.get('admin_id'):
        return redirect('admin_login')

    if request.method == 'POST':
        reg = request.POST['register_number']
        name = request.POST['name']
        phone = request.POST['phone']

        StudentVerification.objects.create(
            register_number=reg,
            name=name,
            phone=phone
        )

        return redirect('view_students')

    return render(request, 'add_student.html')


def view_students(request):
    if not request.session.get('admin_id'):
        return redirect('admin_login')

    students = StudentVerification.objects.all()
    return render(request, 'view_students.html', {'students': students})


def delete_student(request, id):
    if not request.session.get('admin_id'):
        return redirect('admin_login')

    student = StudentVerification.objects.get(id=id)
    student.delete()
    return redirect('view_students')


# ===========================
# 🔥 ROUTE MANAGEMENT
# ===========================

def add_route(request):
    if not request.session.get('admin_id'):
        return redirect('admin_login')

    if request.method == 'POST':
        from_loc = request.POST['from']
        to_loc = request.POST['to']

        Route.objects.create(
            from_location=from_loc,
            to_location=to_loc
        )

        return redirect('view_routes')

    return render(request, 'add_route.html')


def view_routes(request):
    if not request.session.get('admin_id'):
        return redirect('admin_login')

    routes = Route.objects.all()
    return render(request, 'view_routes.html', {'routes': routes})


def delete_route(request, id):
    if not request.session.get('admin_id'):
        return redirect('admin_login')

    route = Route.objects.get(id=id)
    route.delete()
    return redirect('view_routes')

def download_pass(request, id):
    bus_pass = BusPass.objects.get(id=id)

    # Create response
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="bus_pass_{id}.pdf"'

    # Create PDF
    p = canvas.Canvas(response)

    # Content
    p.setFont("Helvetica", 14)

    p.drawString(100, 800, "COLLEGE BUS PASS")
    p.drawString(100, 770, f"Name: {bus_pass.user.username}")
    p.drawString(100, 740, f"Register No: {bus_pass.student.register_number}")  # ✅ FIXED
    p.drawString(100, 710, f"Route: {bus_pass.route}")
    p.drawString(100, 680, f"Valid From: {bus_pass.start_date}")
    p.drawString(100, 650, f"Valid To: {bus_pass.end_date}")
    p.drawString(100, 620, f"Pass ID: {bus_pass.pass_id}")

    p.drawString(100, 580, "Status: APPROVED")

    p.save()

    return response

def pay_pass(request, id):
    bus_pass = BusPass.objects.get(id=id)

    if request.method == 'POST':
        bus_pass.status = 'Paid'
        bus_pass.save()
        return redirect('my_passes')

    return render(request, 'payment.html', {'pass': bus_pass})
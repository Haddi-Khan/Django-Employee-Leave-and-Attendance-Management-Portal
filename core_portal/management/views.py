from django.shortcuts import render, redirect
from django.utils import timezone
from .models import Attendance, LeaveRequest
from django.contrib.auth.decorators import login_required

@login_required
def clock_in_out(request):
    # Get or create attendance record for today
    today = timezone.now().date()
    attendance, created = Attendance.objects.get_or_create(user=request.user, date=today)

    if request.method == 'POST':
        if 'in' in request.POST and not attendance.check_in:
            attendance.check_in = timezone.now()
        elif 'out' in request.POST and not attendance.check_out:
            attendance.check_out = timezone.now()
        attendance.save()
        return redirect('dashboard')

    return render(request, 'management/dashboard.html', {'attendance': attendance})

@login_required
def apply_leave(request):
    if request.method == 'POST':
        LeaveRequest.objects.create(
            user=request.user,
            leave_type=request.POST.get('type'),
            start_date=request.POST.get('start'),
            end_date=request.POST.get('end'),
            reason=request.POST.get('reason')
        )
        return redirect('leave_history')
    return render(request, 'apply_leave.html')


@login_required
def apply_leave(request):
    if request.method == 'POST':
        # Database mein save karna
        LeaveRequest.objects.create(
            user=request.user,
            leave_type=request.POST.get('type'),
            start_date=request.POST.get('start'),
            end_date=request.POST.get('end'),
            reason=request.POST.get('reason')
        )
        return redirect('dashboard')

    return render(request, 'management/apply_leave.html')

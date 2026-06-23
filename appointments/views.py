from django.shortcuts import render, redirect
from .models import Appointment
from .forms import AppointmentForm

def home(request):
    return render(request,'index.html')

def doctors(request):
    return render(request,'doctors.html')

def appointment(request):
    return render(request,'appointment.html')

def contact(request):
    return render(request,'contact.html')

# Home Page
def home(request):
    return render(request, 'index.html')

# Add Appointment
def add_appointment(request):

    form = AppointmentForm()

    if request.method == 'POST':
        form = AppointmentForm(request.POST)

        if form.is_valid():
            form.save()

    return render(request, 'add.html', {'form': form})


# View Appointments
def view_appointments(request):

    appointments = Appointment.objects.all()

    return render(
        request,
        'view.html',
        {'appointments': appointments}
    )


# Update Appointment
def update_appointment(request, id):

    appointment = Appointment.objects.get(id=id)

    form = AppointmentForm(
        request.POST or None,
        instance=appointment
    )

    if form.is_valid():
        form.save()
        return redirect('/view/')

    return render(request, 'add.html', {'form': form})


# Delete Appointment
def delete_appointment(request, id):

    appointment = Appointment.objects.get(id=id)

    appointment.delete()

    return redirect('/view/')

from rest_framework import viewsets
from .serializers import AppointmentSerializer

class AppointmentViewSet(viewsets.ModelViewSet):

    queryset = Appointment.objects.all()

    serializer_class = AppointmentSerializer

def search(request):

    query = request.GET.get('q')

    appointments = Appointment.objects.filter(
        patient_name__icontains=query
    )

    return render(
        request,
        'view.html',
        {'appointments':appointments}
    )
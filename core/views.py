
# Create your views here.
# views.py
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import (
    RescheduleLog, CancellationLog, Patient, Doctor,
    AvailabilitySlot, Appointment, DoctorLeave
)
from .serializers import (
    RescheduleLogSerializer, AppointmentSerializer, DoctorSerializer,
    PatientSerializer, AvailabilitySlotSerializer,
    CancellationLogSerializer, DoctorLeaveSerializer,RegisterSerializer
)
from django.contrib.auth.models import User
from .serializers import RegisterSerializer
from rest_framework.authtoken.models import Token
from rest_framework.permissions import AllowAny
from rest_framework.decorators import api_view, permission_classes

@api_view(['POST'])
@permission_classes([AllowAny])
def register_user(request):
    serializer = RegisterSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.save()
        token, created = Token.objects.get_or_create(user=user)
        return Response({
            'token': token.key,
            'username': user.username
        }, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
def login_user(request):
    from django.contrib.auth import authenticate
    username = request.data.get('username')
    password = request.data.get('password')
    user = authenticate(username=username, password=password)

    if user is not None:
        token, created = Token.objects.get_or_create(user=user)
        return Response({'token': token.key})
    else:
        return Response({'error': 'Invalid credentials'}, status=400)


# --------------------- DOCTOR ---------------------
@api_view(['GET', 'POST'])
def doctor_list_create(request):
    if request.method == 'GET':
        doctors = Doctor.objects.all()
        serializer = DoctorSerializer(doctors, many=True)
        return Response({"status":"success", "data":serializer.data})
    elif request.method == 'POST':
        serializer = DoctorSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response({"status":"failed", "message":serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'PUT', 'DELETE'])
def doctor_detail(request, pk):
    try:
        doctor = Doctor.objects.get(pk=pk)
    except Doctor.DoesNotExist:
        return Response({'error': 'Doctor not found'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = DoctorSerializer(doctor)
        return Response(serializer.data)
    elif request.method == 'PUT':
        serializer = DoctorSerializer(doctor, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    elif request.method == 'DELETE':
        doctor.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

# --------------------- PATIENT ---------------------
@api_view(['GET', 'POST'])
def patient_list_create(request):
    if request.method == 'GET':
        patients = Patient.objects.all()
        serializer = PatientSerializer(patients, many=True)
        return Response(serializer.data)
    elif request.method == 'POST':
        serializer = PatientSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response({"status":"failed", "message":serializer.errors},serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'PUT', 'DELETE'])
def patient_detail(request, pk):
    try:
        patient = Patient.objects.get(pk=pk)
    except Patient.DoesNotExist:
        return Response({'error': 'Patient not found'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = PatientSerializer(patient)
        return Response(serializer.data)
    elif request.method == 'PUT':
        serializer = PatientSerializer(patient, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response({"status":"failed", "message":serializer.errors},serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    elif request.method == 'DELETE':
        patient.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

# --------------------- APPOINTMENT ---------------------
@api_view(['GET', 'POST'])
def appointment_list_create(request):
    if request.method == 'GET':
        appointments = Appointment.objects.all()
        serializer = AppointmentSerializer(appointments, many=True)
        return Response(serializer.data)
    elif request.method == 'POST':
        serializer = AppointmentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'PUT', 'DELETE'])
def appointment_detail(request, pk):
    try:
        appointment = Appointment.objects.get(pk=pk)
    except Appointment.DoesNotExist:
        return Response({'error': 'Appointment not found'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = AppointmentSerializer(appointment)
        return Response(serializer.data)
    elif request.method == 'PUT':
        serializer = AppointmentSerializer(appointment, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response({"status":"failed", "message":serializer.errors},serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    elif request.method == 'DELETE':
        appointment.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

# --------------------- AVAILABILITY SLOT ---------------------
@api_view(['GET', 'POST'])
def availability_list_create(request):
    if request.method == 'GET':
        slots = AvailabilitySlot.objects.all()
        serializer = AvailabilitySlotSerializer(slots, many=True)
        return Response(serializer.data)
    elif request.method == 'POST':
        serializer = AvailabilitySlotSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response({"status":"failed", "message":serializer.errors},serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'PUT', 'DELETE'])
def availability_detail(request, pk):
    try:
        slot = AvailabilitySlot.objects.get(pk=pk)
    except AvailabilitySlot.DoesNotExist:
        return Response({'error': 'Slot not found'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = AvailabilitySlotSerializer(slot)
        return Response(serializer.data)
    elif request.method == 'PUT':
        serializer = AvailabilitySlotSerializer(slot, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    elif request.method == 'DELETE':
        slot.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

# --------------------- DOCTOR LEAVE ---------------------
@api_view(['GET', 'POST'])
def doctorleave_list_create(request):
    if request.method == 'GET':
        leaves = DoctorLeave.objects.all()
        serializer = DoctorLeaveSerializer(leaves, many=True)
        return Response(serializer.data)
    elif request.method == 'POST':
        serializer = DoctorLeaveSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'PUT', 'DELETE'])
def doctorleave_detail(request, pk):
    try:
        leave = DoctorLeave.objects.get(pk=pk)
    except DoctorLeave.DoesNotExist:
        return Response({'error': 'Leave not found'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = DoctorLeaveSerializer(leave)
        return Response(serializer.data)
    elif request.method == 'PUT':
        serializer = DoctorLeaveSerializer(leave, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    elif request.method == 'DELETE':
        leave.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

# --------------------- RESCHEDULE LOG ---------------------
@api_view(['GET', 'POST'])
def reschedulelog_list_create(request):
    if request.method == 'GET':
        logs = RescheduleLog.objects.all()
        serializer = RescheduleLogSerializer(logs, many=True)
        return Response(serializer.data)
    elif request.method == 'POST':
        serializer = RescheduleLogSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response({"status":"failed", "message":serializer.errors},serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'PUT', 'DELETE'])
def reschedulelog_detail(request, pk):
    try:
        log = RescheduleLog.objects.get(pk=pk)
    except RescheduleLog.DoesNotExist:
        return Response({'error': 'Log not found'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = RescheduleLogSerializer(log)
        return Response(serializer.data)
    elif request.method == 'PUT':
        serializer = RescheduleLogSerializer(log, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response({"status":"failed", "message":serializer.errors},serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    elif request.method == 'DELETE':
        log.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

# --------------------- CANCELLATION LOG ---------------------
@api_view(['GET', 'POST'])
def cancellog_list_create(request):
    if request.method == 'GET':
        logs = CancellationLog.objects.all()
        serializer = CancellationLogSerializer(logs, many=True)
        return Response(serializer.data)
    elif request.method == 'POST':
        serializer = CancellationLogSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'PUT', 'DELETE'])
def cancellog_detail(request, pk):
    try:
        log = CancellationLog.objects.get(pk=pk)
    except CancellationLog.DoesNotExist:
        return Response({'error': 'Log not found'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = CancellationLogSerializer(log)
        return Response(serializer.data)
    elif request.method == 'PUT':
        serializer = CancellationLogSerializer(log, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    elif request.method == 'DELETE':
        log.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

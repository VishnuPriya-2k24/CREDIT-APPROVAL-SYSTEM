from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import CreditApplication
from .serializers import CreditApplicationSerializer

@api_view(['POST'])
def apply_credit(request):
    serializer = CreditApplicationSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=400)


@api_view(['GET'])
def get_applications(request):
    apps = CreditApplication.objects.all()
    serializer = CreditApplicationSerializer(apps, many=True)
    return Response(serializer.data)
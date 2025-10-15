from rest_framework import viewsets
from .models import Tarea
from .serializers import TareaSerializer

# Create your views here.

class TareaViewSet(viewsets.ModelViewSet):
    """
    API endpoint para gestionar tareas.
    
    Permite listar, crear, ver detalle, actualizar y eliminar tareas.
    """
    queryset = Tarea.objects.all()
    serializer_class = TareaSerializer
    
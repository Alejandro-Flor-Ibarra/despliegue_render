from django.utils import timezone
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .mongo import resultados
from .serializers import ResultadoSerializer


@api_view(["GET", "POST"])
def resultados_api(request):
    if request.method == "GET":
        documentos = list(
            resultados.find({}, {"_id": 0})
            .sort("fecha", -1)
            .limit(20)
        )
        serializer = ResultadoSerializer(documentos, many=True)
        return Response(serializer.data)

    serializer = ResultadoSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)

    documento = {
        "operacion": serializer.validated_data["operacion"],
        "resultado": serializer.validated_data["resultado"],
        "fecha": timezone.now(),
    }
    resultados.insert_one(documento)

    respuesta = ResultadoSerializer(documento)
    return Response(respuesta.data, status=status.HTTP_201_CREATED)
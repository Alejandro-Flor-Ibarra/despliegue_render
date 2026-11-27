import math
import re

from rest_framework import serializers


EXPRESION_VALIDA = re.compile(r"^[0-9+\-*/. ()]+$")


class ResultadoSerializer(serializers.Serializer):
    operacion = serializers.CharField(max_length=100)
    resultado = serializers.FloatField()
    fecha = serializers.DateTimeField(read_only=True)

    def validate_operacion(self, value):
        if not EXPRESION_VALIDA.fullmatch(value):
            raise serializers.ValidationError(
                "La operación contiene caracteres no permitidos."
            )
        return value

    def validate_resultado(self, value):
        if not math.isfinite(value):
            raise serializers.ValidationError(
                "El resultado debe ser un número finito."
            )
        return value
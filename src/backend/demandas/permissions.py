from django.core.exceptions import PermissionDenied
from django.shortcuts import get_object_or_404

from .models import Demanda


def eh_gerente(user):
    return (
        user.is_staff
        or user.is_superuser
        or user.groups.filter(name="Gerencia").exists()
    )


def demandas_visiveis(user):
    qs = Demanda.objects.select_related("fiscal")
    return qs if eh_gerente(user) else qs.filter(fiscal=user)


def demanda_do_fiscal(user, numero):
    if eh_gerente(user):
        raise PermissionDenied(
            "Somente o fiscal responsável pode executar esta ação."
        )

    return get_object_or_404(
        demandas_visiveis(user),
        numero=numero
    )
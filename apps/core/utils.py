from django.utils import timezone


def generer_numero(prefix, model, field_name="numero"):
    """Génère un numéro de document du type PREFIX-ANNEE-0001, unique et incrémental."""
    year = timezone.now().year
    base = f"{prefix}-{year}-"
    count = model.objects.filter(**{f"{field_name}__startswith": base}).count() + 1
    numero = f"{base}{count:04d}"
    # Sécurité anti-collision si un numéro a été supprimé entre-temps
    while model.objects.filter(**{field_name: numero}).exists():
        count += 1
        numero = f"{base}{count:04d}"
    return numero

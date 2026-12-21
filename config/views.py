from rest_framework.decorators import api_view
from rest_framework.response import Response


@api_view(["GET"])
def health(request):
    """Controllo di salute: risponde se l'applicazione è attiva."""
    return Response({"status": "ok"})

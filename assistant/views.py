import json
import uuid

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST

from .agent import answer
from .models import ChatMessage


@csrf_exempt
@require_POST
def chat(request):
    try:
        payload = json.loads(request.body.decode("utf-8"))
    except json.JSONDecodeError:
        return JsonResponse({"error": "Invalid JSON."}, status=400)

    message = (payload.get("message") or "").strip()
    session_id = (payload.get("session_id") or "").strip() or uuid.uuid4().hex
    if not message:
        return JsonResponse({"error": "Message is required."}, status=400)

    history = list(ChatMessage.objects.filter(session_id=session_id).values("role", "message"))
    ChatMessage.objects.create(session_id=session_id, role="user", message=message)
    intent, reply = answer(message, history)
    ChatMessage.objects.create(session_id=session_id, role="assistant", message=reply, intent=intent)

    return JsonResponse({"session_id": session_id, "intent": intent, "reply": reply})

# SilverSkill API

## Approved Services

```text
GET /api/services/
```

Returns approved services whose retiree profiles are also approved.

## Service Detail

```text
GET /api/services/<id>/
```

Returns one approved service.

## Chatbot

```text
POST /assistant/chat/
Content-Type: application/json
```

Request:

```json
{
  "message": "How do retirees sign up?",
  "session_id": "optional-existing-session"
}
```

Response:

```json
{
  "session_id": "generated-or-existing-session",
  "intent": "signup",
  "reply": "Retired professionals can sign up..."
}
```

The chatbot uses built-in SilverSkill-specific logic by default. If `OPENAI_API_KEY` is configured, it can call the OpenAI Responses API.

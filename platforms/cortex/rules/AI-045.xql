dataset = ai_events_raw
| filter ai_schema = "ai1" and ai_action = "model_admin" and ai_result = "success" and ai_object = "ollama" and ai_trust = "unapproved"

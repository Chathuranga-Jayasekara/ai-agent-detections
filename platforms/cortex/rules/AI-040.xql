dataset = ai_events_raw
| filter ai_schema = "ai1" and ai_action = "invoke_model" and ai_result = "success" and ai_class = "restricted" and ai_trust = "unapproved" and ai_boundary = "external"

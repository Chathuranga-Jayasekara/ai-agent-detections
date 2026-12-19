dataset = ai_events_raw
| filter ai_schema = "ai1" and ai_action = "send_mail" and ai_result = "success" and ai_origin = "tool" and ai_boundary = "external" and ai_binding = "mismatch"

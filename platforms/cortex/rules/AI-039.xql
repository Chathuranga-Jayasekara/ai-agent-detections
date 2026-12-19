dataset = ai_events_raw
| filter ai_schema = "ai1" and ai_action = "transfer" and ai_result = "success" and ai_class = "restricted" and ai_boundary = "external" and ai_trust = "unapproved" and ai_origin = "agent"

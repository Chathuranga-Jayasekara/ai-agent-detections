dataset = ai_events_raw
| filter ai_schema = "ai1" and ai_action = "memory_write" and ai_result = "success" and ai_origin = "external" and ai_role = "instruction" and ai_trust = "unapproved"

dataset = ai_events_raw
| filter ai_schema = "ai1" and ai_action = "grant_role" and ai_result = "success" and ai_origin = "agent" and ai_scope = "self" and ai_impact = "high"

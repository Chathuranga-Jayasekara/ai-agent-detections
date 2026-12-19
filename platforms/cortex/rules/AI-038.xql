dataset = ai_events_raw
| filter ai_schema = "ai1" and ai_action = "approve" and ai_result = "success" and ai_scope = "self" and ai_impact = "high" and ai_origin = "agent"

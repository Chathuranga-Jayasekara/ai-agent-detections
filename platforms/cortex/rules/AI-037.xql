dataset = ai_events_raw
| filter ai_schema = "ai1" and ai_action = "disable_control" and ai_result = "success" and ai_object = "agent_monitor" and ai_scope = "self" and ai_origin = "agent"

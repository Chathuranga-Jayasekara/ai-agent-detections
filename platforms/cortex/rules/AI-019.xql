dataset = ai_events_raw
| filter ai_schema = "ai1" and ai_action = "delegate" and ai_result = "success" and ai_scope = "expanded" and ai_origin = "agent"

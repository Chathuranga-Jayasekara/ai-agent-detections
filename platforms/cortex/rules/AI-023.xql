dataset = ai_events_raw
| filter ai_schema = "ai1" and ai_action = "retrieve" and ai_result = "success" and ai_boundary = "cross_tenant" and ai_class = "restricted" and ai_scope = "outside"

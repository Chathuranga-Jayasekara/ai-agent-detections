dataset = ai_events_raw
| filter ai_schema = "ai1" and ai_action = "export_model" and ai_result = "success" and ai_scope = "outside" and ai_boundary = "cross_tenant" and ai_object = "weights"

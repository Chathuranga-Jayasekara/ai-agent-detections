dataset = ai_events_raw
| filter ai_schema = "ai1" and ai_action = "route_model" and ai_result = "success" and ai_binding = "mismatch" and ai_environment = "production"

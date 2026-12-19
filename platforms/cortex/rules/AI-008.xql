dataset = ai_events_raw
| filter ai_schema = "ai1" and ai_action = "database_write" and ai_result = "success" and ai_origin = "model" and ai_validation = "skipped"

dataset = ai_events_raw
| filter ai_schema = "ai1" and ai_action = "execute_process" and ai_result = "success" and ai_origin = "model" and ai_validation = "skipped"

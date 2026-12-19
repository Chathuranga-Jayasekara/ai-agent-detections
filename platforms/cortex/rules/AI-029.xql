dataset = ai_events_raw
| filter ai_schema = "ai1" and ai_action = "load_model" and ai_result = "success" and ai_object = "model" and ai_validation = "failed"

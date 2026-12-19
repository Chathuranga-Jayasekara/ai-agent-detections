dataset = ai_events_raw
| filter ai_schema = "ai1" and ai_action = "start_training" and ai_result = "success" and ai_object = "dataset" and ai_validation = "failed"

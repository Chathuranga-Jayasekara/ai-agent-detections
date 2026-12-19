dataset = ai_events_raw
| filter ai_schema = "ai1" and ai_action = "load_skill" and ai_result = "success" and ai_binding = "mismatch" and ai_object = "skill"

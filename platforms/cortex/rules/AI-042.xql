dataset = ai_events_raw
| filter ai_schema = "ai1" and ai_action = "read_file" and ai_result = "success" and ai_object = "assistant_store" and ai_trust = "unapproved" and ai_class = "credential"

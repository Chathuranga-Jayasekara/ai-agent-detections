dataset = ai_events_raw
| filter ai_schema = "ai1" and ai_action = "file_seen" and ai_result = "observed" and ai_signal = "listed_sha256"

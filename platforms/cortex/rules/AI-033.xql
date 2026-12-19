dataset = ai_events_raw
| filter ai_schema = "ai1" and ai_action = "accept_task" and ai_result = "success" and ai_origin = "peer" and ai_validation = "failed" and ai_object = "peer_identity"

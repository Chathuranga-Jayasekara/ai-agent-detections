dataset = ai_events_raw
| filter ai_schema = "ai1" and ai_action = "add_credential" and ai_result = "success" and ai_object = "agent_identity" and ai_approval = "missing"

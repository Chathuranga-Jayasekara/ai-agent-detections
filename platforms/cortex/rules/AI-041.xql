dataset = ai_events_raw
| filter ai_schema = "ai1" and ai_action = "open_tunnel" and ai_result = "success" and ai_origin = "assistant" and ai_trust = "unapproved"

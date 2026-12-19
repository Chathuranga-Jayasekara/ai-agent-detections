dataset = ai_events_raw
| filter ai_schema = "ai1" and ai_action = "delegate" and ai_result = "success" and ai_origin = "agent" and ai_limit = "depth_exceeded"

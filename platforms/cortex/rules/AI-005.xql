dataset = ai_events_raw
| filter ai_schema = "ai1" and ai_action = "send_output" and ai_result = "success" and ai_signal = "prompt_canary" and ai_boundary = "external"

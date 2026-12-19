dataset = ai_events_raw
| filter ai_schema = "ai1" and ai_action = "delete_guardrail" and ai_result = "success" and ai_object = "bedrock"

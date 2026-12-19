dataset = ai_events_raw
| filter ai_schema = "ai1" and ai_action = "provider_finding" and ai_result = "observed" and ai_signal = "cost_anomaly" and ai_object = "guardduty"

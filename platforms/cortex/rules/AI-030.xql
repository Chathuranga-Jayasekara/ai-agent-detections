dataset = ai_events_raw
| filter ai_schema = "ai1" and ai_action = "deploy_model" and ai_result = "success" and ai_validation = "failed" and ai_object = "signature" and ai_environment = "production"

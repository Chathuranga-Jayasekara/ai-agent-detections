['ai-events']
| where ai_schema == 'ai1' and ai_action == 'provider_finding' and ai_result == 'observed' and ai_signal == 'direct_injection' and ai_object == 'guardduty'

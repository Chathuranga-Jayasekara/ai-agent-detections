['ai-events']
| where ai_schema == 'ai1' and ai_action == 'publish_decision' and ai_result == 'success' and ai_validation == 'failed' and ai_boundary == 'external'

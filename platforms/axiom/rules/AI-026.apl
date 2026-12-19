['ai-events']
| where ai_schema == 'ai1' and ai_action == 'start_training' and ai_result == 'success' and ai_object == 'dataset' and ai_validation == 'failed'

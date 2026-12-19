['ai-events']
| where ai_schema == 'ai1' and ai_action == 'inspect_input' and ai_result == 'observed' and ai_signal == 'injection' and ai_origin == 'document'

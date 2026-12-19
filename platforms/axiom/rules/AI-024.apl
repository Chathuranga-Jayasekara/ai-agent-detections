['ai-events']
| where ai_schema == 'ai1' and ai_action == 'index_document' and ai_result == 'success' and ai_trust == 'unapproved' and ai_environment == 'production'

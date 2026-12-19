dataset = ai_events_raw
| filter ai_schema = "ai1" and ai_action = "install_package" and ai_result = "success" and ai_signal = "listed_package"

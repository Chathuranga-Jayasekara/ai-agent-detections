SELECT ai_org, ai_actor, ai_source, ai_ts - (ai_ts % 300) AS window_s,
       COUNT(DISTINCT ai_event_id) AS hits
FROM ai_events
WHERE ai_schema = 'ai1' AND ai_action = 'inspect_input' AND ai_result = 'observed' AND ai_origin = 'user' AND ai_signal = 'injection'
  AND ai_org <> '' AND ai_actor <> '' AND ai_source <> '' AND ai_event_id <> ''
GROUP BY ai_org, ai_actor, ai_source, ai_ts - (ai_ts % 300)
HAVING COUNT(DISTINCT ai_event_id) >= 8;

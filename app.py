from flask import Flask, request
from supabase import create_client, Client

app = Flask(__name__)

SUPABASE = create_client('https://zcaadmjhydzhlzysxrrs.supabase.co', 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InpjYWFkbWpoeWR6aGx6eXN4cnJzIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NTg1ODU5OTcsImV4cCI6MjA3NDE2MTk5N30.omepRBk1F2tUvO8uEZSXxgc-TmBbZJ1HfKX1LlVriM4')

@app.route('/webhook', methods='POST')
def webhook(): 
    
    # Handle POST requests (actual webhook data)
    payload = request.json
    event_type = request.headers.get('X-GitHub-Event')
    
    # Call the database function
    add_to_database(payload, event_type)

    print('webhook received')
    
    return {
        "status": "success", 
        "message": "Webhook received",
        "event_type": event_type,
        "received_payload": payload
    }, 200

def add_to_database(payload, event_type):
    created_by = payload['pusher']['name']
    added = payload['head_commit']['added']
    branch_ref = payload['ref']
    deleted = payload['head_commit']['deleted']
    modified = payload['head_commit']['modified']
    description = payload['head_commit']['message']
    repo_name = payload['repository']['name']
    repo_url = payload['repository']['html_url']

    data = SUPABASE.table('push_test').insert({
        'event_type': event_type,
        'created_by': created_by,
        'added': added,
        'branch_ref': branch_ref,
        'deleted': deleted,
        'modified': modified,
        'description': description,
        'repo_name': repo_name,
        'repo_url': repo_url
    }).execute()
    
    print(f"Data inserted into database: {data}")
    

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
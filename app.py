from flask import Flask, request
from supabase import create_client, Client

app = Flask(__name__)

SUPABASE = create_client('https://zcaadmjhydzhlzysxrrs.supabase.co', 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InpjYWFkbWpoeWR6aGx6eXN4cnJzIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NTg1ODU5OTcsImV4cCI6MjA3NDE2MTk5N30.omepRBk1F2tUvO8uEZSXxgc-TmBbZJ1HfKX1LlVriM4')

@app.route('/webhook', methods=['GET', 'POST', 'OPTIONS'])
def webhook(): 
    
    # Handle different request methods
    if request.method == "GET":
        return {"status": "ok", "message": "Webhook endpoint is active"}, 200
    
    if request.method == "OPTIONS":
        return "", 200
    
    try:
        # Handle POST requests (actual webhook data)
        payload = request.json
        event_type = request.headers.get('X-GitHub-Event')
        
        print(f'Webhook received: {event_type}')
        
        # Try to save to database, but don't let it block the response
        try:
            add_to_database(payload, event_type)
            print('Data saved to database successfully')
        except Exception as db_error:
            print(f'Database error (non-blocking): {db_error}')
        
        # Always respond quickly to GitHub
        return {
            "status": "success", 
            "message": "Webhook received",
            "event_type": event_type
        }, 200
        
    except Exception as e:
        print(f'Webhook error: {e}')
        return {
            "status": "error", 
            "message": "Webhook processing failed"
        }, 500

def add_to_database(payload, event_type):
    try:
        created_at = payload['head_commit']['timestamp']
        created_by = payload['pusher']['name']
        added = payload['head_commit']['added']
        branch_ref = payload['ref']
        removed = payload['head_commit']['removed']
        modified = payload['head_commit']['modified']
        description = payload['head_commit']['message']
        repo_name = payload['repository']['name']
        repo_url = payload['repository']['html_url']

        data = SUPABASE.table('push_test').insert({
            'created_at': created_at,
            'event_type': event_type,
            'created_by': created_by,
            'added': added,
            'branch_ref': branch_ref,
            'removed': removed,
            'modified': modified,
            'description': description,
            'repo_name': repo_name,
            'repo_url': repo_url
        }).execute()
        
        print(f"Data inserted into database: {data}")
        return True
        
    except Exception as e:
        print(f"Database error: {e}")
        return False
    

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
from flask import Flask, jsonify, request
from service import Main
import threading

app = Flask(__name__)

# A simple route to test the server
@app.route('/')
def hello():
    return "Hello, this is your Python server!"

# Example API endpoint that returns some data
@app.route('/campaign/run', methods=['POST'])
def get_data():
    content = request.json
    print(content["start_time"],
    content["end_time"],
    content["gap"],
    content["esp"],
    content["no_of_followups"],
    content["no_of_scheduled"],
    content["mails_per_round"],
    content["campaign_id"],
    content["org_id"],
    "scheduler-new-str.log",)
    campaign = Main(
        start_time=content["start_time"], 
        end_time=content["end_time"], 
        gap=content["gap"], 
        esp=content["esp"],
        no_of_followups=content["no_of_followups"],
        no_of_scheduled=content["no_of_scheduled"],
        mails_per_round=content["mails_per_round"],
        campaign_id=content["campaign_id"],
        org_id=content["org_id"],
        log_file="scheduler-new-str.log",
        )

    # Start the scheduler in a new thread
    scheduler_thread = threading.Thread(target=campaign.run_scheduler)
    scheduler_thread.start()
    data = {
        "message": "started server",
        "status": "success"
    }
    return jsonify(data)


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5050)

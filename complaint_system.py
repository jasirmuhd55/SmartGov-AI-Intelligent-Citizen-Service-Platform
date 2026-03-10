import uuid

complaints = {}

def generate_complaint_id():
    return "CMP-" + str(uuid.uuid4())[:8]

def register_complaint(department, description, priority):
    complaint_id = generate_complaint_id()

    complaints[complaint_id] = {
        "department": department,
        "description": description,
        "priority": priority,
        "status": "Pending"
    }

    return complaint_id


def track_complaint(complaint_id):

    if complaint_id in complaints:

        return complaints[complaint_id]["status"]

    else:

        return "Complaint ID not found."
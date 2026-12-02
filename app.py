import json

# Step 1: Simulate athenahealth EHR data
def get_patient_data():
    return {
        "patient_id": "1001",
        "patient_name": "Demo Patient",
        "diagnosis": "Type 2 Diabetes",
        "discharge_summary": (
            "Patient discharged in stable condition. "
            "Continue prescribed medications. "
            "Follow up with primary care within 7 days. "
            "Repeat HbA1c test in 3 months."
        )
    }

# Step 2: Retrieve patient data
patient = get_patient_data()

print("Patient data retrieved from mock EHR:")
print(json.dumps(patient, indent=2))

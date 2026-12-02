import json

# Step 1: Mock athenahealth EHR data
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

# Step 2: Construct AI prompt
patient = get_patient_data()

prompt = f"""
Extract follow-up tasks from the discharge summary.
Return the results in JSON format.
Do not invent additional instructions.

Discharge summary:
{patient['discharge_summary']}
"""

# Step 3: Simulate Azure OpenAI API response
def call_azure_openai(prompt):
    return json.dumps({
        "follow_up_tasks": [
            {
                "task": "Continue prescribed medications",
                "timeline": "Ongoing"
            },
            {
                "task": "Primary care appointment",
                "timeline": "Within 7 days"
            },
            {
                "task": "Repeat HbA1c test",
                "timeline": "3 months"
            }
        ]
    })

# Step 4: Parse and validate AI response
response = call_azure_openai(prompt)
result = json.loads(response)

assert isinstance(result["follow_up_tasks"], list)

# Step 5: Display results
print("AI Prompt:")
print(prompt)

print("AI Extracted Follow-up Tasks:")
print(json.dumps(result, indent=2))

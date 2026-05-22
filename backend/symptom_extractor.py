from symptom_list import symptom_list

def extract_symptoms(user_input):

    detected_symptoms = []

    user_input = user_input.lower()

    for symptom in symptom_list:

        if symptom in user_input:
            detected_symptoms.append(symptom)

    return detected_symptoms

# json format return honar
import requests, json, openai

# --- Local LLM via Ollama ---
def explain_with_ollama(pred_label, patient_data):
    try:
        prompt = f"""
        The patient shows {pred_label}.
        Based on their health indicators: {patient_data.to_dict()}.
        Explain the possible medical reasons and provide 3 preventive health tips.
        """
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={"model": "llama3", "prompt": prompt},
            timeout=60,
        )
        result = ""
        for line in response.iter_lines():
            if line:
                data = json.loads(line)
                result += data.get("response", "")
        return result.strip()
    except Exception as e:
        return f"Ollama explanation unavailable: {e}"

# --- GPT (cloud) ---
def explain_with_gpt(pred_label, patient_data, api_key):
    try:
        openai.api_key = api_key
        prompt = f"""
        The model predicts **{pred_label}** for the following patient data:
        {patient_data.to_dict()}
        Provide a short explanation and 3 preventive health tips in bullet points.
        """
        response = openai.ChatCompletion.create(
            model="gpt-4-turbo",
            messages=[{"role": "user", "content": prompt}]
        )
        return response["choices"][0]["message"]["content"]
    except Exception as e:
        return f"GPT explanation unavailable: {e}"

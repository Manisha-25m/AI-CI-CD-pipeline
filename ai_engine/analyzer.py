import ollama

def analyze_pipeline(logs):

    prompt = f"""
    Analyze the following CI/CD pipeline logs and identify issues.
    Provide optimization suggestions.

    Logs:
    {logs}
    """

    client = ollama.Client(host="http://host.docker.internal:11434")

    response = client.chat(
        model="gemma3:1b",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response['message']['content']
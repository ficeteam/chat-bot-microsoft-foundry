import os
from openai import AzureOpenAI
from flask import Flask, render_template, redirect,request

app = Flask(__name__)

@app.route('/')
def Index():
    return render_template('index.html')

@app.route('/chat',methods=['POST'])
def Chat():
    prompt = request.form.get('chat')
    
    endpoint = "https://ai-trainer7035ai548915435174.openai.azure.com/"
    model_name = "gpt-4o"
    deployment = "gpt-4o-2"

    subscription_key = "5bDJFIXjjJu2KqwYDGKScMUIFuOdMZKwpUvcE5aVYlGdHCq4MUdqJQQJ99CCACHYHv6XJ3w3AAAAACOGO9IV"
    api_version = "2024-12-01-preview"

    client = AzureOpenAI(
        api_version=api_version,
        azure_endpoint=endpoint,
        api_key=subscription_key,
    )

    response = client.chat.completions.create(
        messages=[
            {
                "role": "system",
                "content": "You are a helpful assistant.",
            },
            {
                "role": "user",
                "content": prompt,
            }
        ],
        max_tokens=4096,
        temperature=1.0,
        top_p=1.0,
        model=deployment
    )

    output = response.choices[0].message.content

    return render_template('index.html',output=output)
    

if __name__ == "__main__":
    app.run()


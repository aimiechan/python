from openai import OpenAI

client = OpenAI(api_key="API_KEY")

messages = []

while True:
	msg = input("You: ")
	
	if msg.lower() in ("exit", "quit"):
		break
	
	messages.append({"role": "user", "content": msg })
	
	response = client.chat.completions.create(
		model="gpt-5.4-mini,
		message =[{"role": "user", "content": msg }]
	)
	
	reply = response.choices[0].message.content
	messages.append({"role": "assistant", "content": msg })
	
	print(f"Bot: {reply})
	
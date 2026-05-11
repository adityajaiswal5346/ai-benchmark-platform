from models.loader import load_model

tokenizer, model = load_model()

prompt = "Explain machine learning in simple words"

inputs = tokenizer(prompt, return_tensors="pt")

output = model.generate(**inputs, max_new_tokens=100)

response = tokenizer.decode(output[0], skip_special_tokens=True)

print("\nResponse:\n")
print(response)
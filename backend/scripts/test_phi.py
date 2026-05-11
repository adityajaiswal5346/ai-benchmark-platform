from models.model_client import generate_text

print("🚀 Starting Phi-2 test...")

model_name = "microsoft/phi-1_5"
prompt = "Explain machine learning simply"

print("📦 Loading + Generating...")

response, tps = generate_text(model_name, prompt)

print("\n✅ Response:\n")
print(response)

print(f"\n⚡ Tokens/sec: {tps}")
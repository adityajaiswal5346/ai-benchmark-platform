from transformers import AutoTokenizer, AutoModelForCausalLM
import torch

loaded_models = {}

def load_model(model_name = "microsoft/phi-1_5"):
    if model_name in loaded_models:
        return loaded_models[model_name]

    print("Loading model... (first time will take time)")

    tokenizer = AutoTokenizer.from_pretrained(model_name)

    model = AutoModelForCausalLM.from_pretrained(
    model_name,
    torch_dtype="auto",
    low_cpu_mem_usage=True
)

    loaded_models[model_name] = (tokenizer, model)

    return tokenizer, model
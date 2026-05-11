from transformers import (
    AutoTokenizer,
    AutoModelForCausalLM
)

import torch
import time

# GLOBAL CACHE
loaded_models = {}
loaded_tokenizers = {}

def load_model(model_name):

    # LOAD ONLY ONCE
    if model_name in loaded_models:
        return (
            loaded_models[model_name],
            loaded_tokenizers[model_name]
        )

    print(f"Loading model: {model_name}")

    tokenizer = AutoTokenizer.from_pretrained(
        model_name,
        trust_remote_code=True
    )

    model = AutoModelForCausalLM.from_pretrained(
        model_name,
        trust_remote_code=True,
        torch_dtype=torch.float32
    )

    model.eval()

    loaded_models[model_name] = model
    loaded_tokenizers[model_name] = tokenizer

    return model, tokenizer


def generate_text(model_name, prompt):

    model, tokenizer = load_model(model_name)

    # BETTER PROMPT FORMAT
    formatted_prompt = f"""
You are a helpful AI assistant.

Question:
{prompt}

Answer:
"""

    inputs = tokenizer(
        formatted_prompt,
        return_tensors="pt"
    )

    start = time.time()

    with torch.no_grad():

        outputs = model.generate(
            **inputs,

            max_new_tokens=120,

            temperature=0.7,
            top_p=0.9,

            do_sample=True,

            repetition_penalty=1.1,

            pad_token_id=tokenizer.eos_token_id
        )

    end = time.time()

    generated_text = tokenizer.decode(
        outputs[0],
        skip_special_tokens=True
    )

    # REMOVE PROMPT PART
    response = generated_text.replace(
        formatted_prompt,
        ""
    ).strip()

    # TOKEN SPEED
    total_tokens = outputs[0].shape[0]

    tokens_per_sec = round(
        total_tokens / (end - start),
        2
    )

    return response, tokens_per_sec
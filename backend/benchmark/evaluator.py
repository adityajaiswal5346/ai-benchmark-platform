import json
from models.model_client import generate_text
from models.router import get_model_name


# 🔹 Simple scoring function
def score_response(output, expected):
    output = output.lower()
    expected = expected.lower()

    # check partial keywords
    keywords = expected.split()

    match_count = 0
    for word in keywords:
        if word in output:
            match_count += 1

    score = match_count / len(keywords)

    return round(score, 2)


# 🔹 Run evaluation
def run_evaluation():
    with open("data/prompts.json", "r") as f:
        dataset = json.load(f)

    models = ["small", "medium"]

    results = []

    for model in models:
        print(f"\nEvaluating model: {model}")

        total_score = 0

        for item in dataset:
            prompt = item["prompt"]
            expected = item["expected"]

            response, _ = generate_text(get_model_name(model), prompt)

            score = score_response(response, expected)
            total_score += score

            print(f"Prompt: {prompt}")
            print(f"Score: {score}")
            print(f"Response: {response}\n")

        accuracy = round(total_score / len(dataset), 2)

        results.append({
            "model": model,
            "accuracy": accuracy
        })

        print(f"Accuracy for {model}: {accuracy}\n")

    return results


if __name__ == "__main__":
    data = run_evaluation()

    # save evaluation results
    with open("reports/evaluation.json", "w") as f:
        json.dump(data, f, indent=4)

    print("\n✅ Evaluation results saved in reports/evaluation.json")
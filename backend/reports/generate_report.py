import json


# 🔹 Load benchmark results
with open("reports/results.json", "r") as f:
    benchmark_data = json.load(f)

# 🔹 Load evaluation results
with open("reports/evaluation.json", "r") as f:
    evaluation_data = json.load(f)


# 🔹 Create evaluation lookup
accuracy_lookup = {}

for item in evaluation_data:
    accuracy_lookup[item["model"]] = item["accuracy"]


# 🔹 Aggregate benchmark metrics
model_stats = {}

for item in benchmark_data:
    model = item["model"]

    if model not in model_stats:
        model_stats[model] = {
            "latencies": [],
            "tokens_per_sec": [],
            "throughput": [],
            "ram": []
        }

    model_stats[model]["latencies"].append(item["avg_latency"])
    model_stats[model]["tokens_per_sec"].append(item["tokens_per_sec"])
    model_stats[model]["throughput"].append(item["throughput_time_5_users"])
    model_stats[model]["ram"].append(item["ram_used"])


# 🔹 Final report
final_report = []

for model, stats in model_stats.items():

    avg_latency = round(sum(stats["latencies"]) / len(stats["latencies"]), 2)

    avg_tps = round(sum(stats["tokens_per_sec"]) / len(stats["tokens_per_sec"]), 2)

    avg_throughput = round(sum(stats["throughput"]) / len(stats["throughput"]), 2)

    avg_ram = round(sum(stats["ram"]) / len(stats["ram"]), 2)

    accuracy = accuracy_lookup.get(model, 0)

    # 🔥 Recommendation logic
    if accuracy >= 0.4:
        recommendation = "Best for quality-focused tasks"
    elif avg_latency < 2:
        recommendation = "Best for real-time applications"
    else:
        recommendation = "Balanced performance"

    final_report.append({
        "model": model,
        "avg_latency": avg_latency,
        "avg_tokens_per_sec": avg_tps,
        "avg_throughput_time": avg_throughput,
        "avg_ram_usage": avg_ram,
        "accuracy": accuracy,
        "recommendation": recommendation
    })


# 🔹 Print final report
print("\n🚀 FINAL MODEL COMPARISON REPORT\n")

for item in final_report:
    print("=" * 50)
    print(f"Model: {item['model']}")
    print(f"Latency: {item['avg_latency']} sec")
    print(f"Tokens/sec: {item['avg_tokens_per_sec']}")
    print(f"Throughput (5 users): {item['avg_throughput_time']} sec")
    print(f"RAM Usage: {item['avg_ram_usage']} GB")
    print(f"Accuracy: {item['accuracy']}")
    print(f"Recommendation: {item['recommendation']}")
    print("=" * 50)


# 🔹 Save final report
with open("reports/final_report.json", "w") as f:
    json.dump(final_report, f, indent=4)

print("\n Final report saved in reports/final_report.json")
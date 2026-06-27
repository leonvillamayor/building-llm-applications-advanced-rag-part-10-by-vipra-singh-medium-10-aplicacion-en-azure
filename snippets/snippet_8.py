from azure.ai.evaluation import evaluate, GroundednessEvaluator, RelevanceEvaluator

eval_result = evaluate(
    data="golden_set.jsonl",
    evaluators={
        "groundedness": GroundednessEvaluator(model_config=judge_cfg),
        "relevance": RelevanceEvaluator(model_config=judge_cfg),
    },
    azure_ai_project=project_scope,
    output_path="./eval_run.html",
)
print(eval_result["metrics"])
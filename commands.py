import argparse

SERVE_CMD = lambda model: f"vllm serve {model} --port 9521"
HEALTH_CMD = lambda model: f"""curl http://localhost:9521/v1/chat/completions -H "Content-Type: application/json" -d '{{
  "model": "{model}",
  "messages": [
    {{"role": "user", "content": "Give me a short introduction to large language models."}}
  ],
  "temperature": 0.6,
  "top_p": 0.95,
  "top_k": 20,
  "max_tokens": 32768
}}'
"""
RERANK_CMD = lambda model: f"""
python src/rank_llm/scripts/run_rank_llm.py  --model_path={model} \
    --top_k_candidates=100 \
    --dataset=dl20 \
    --retrieval_method=bm25 \
    --prompt_template_path=src/rank_llm/rerank/prompt_templates/rank_gpt_apeer_template.yaml \
    --context_size=4096 \
    --base_url="http://localhost:9521/v1" 
"""

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", type=str, required=True)
    args = parser.parse_args()
    print(f"SERVE_CMD: {SERVE_CMD(args.model)}")
    print(f"HEALTH_CMD: {HEALTH_CMD(args.model)}")
    print(f"RERANK_CMD: {RERANK_CMD(args.model)}")

if __name__ == "__main__":
    main()
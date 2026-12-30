
import json
from pathlib import Path

from app.rag.retriever import retrieve_policy_chunks

PROJECT_ROOT = Path(__file__).resolve().parents[2]
EVALUATION_FILE = (
    PROJECT_ROOT / "app" / "rag" / "rag_evaluation_questions.json"
)


def evaluate_retrieval():
    with open(EVALUATION_FILE, "r", encoding="utf-8") as file:
        questions = json.load(file)

    answerable_questions = [
        item for item in questions if item["answerable"]
    ]

    unanswerable_questions = [
        item for item in questions if not item["answerable"]
    ]

    hit_at_1 = 0
    hit_at_3 = 0
    hit_at_5 = 0
    reciprocal_ranks = []

    print("\n========== RETRIEVAL RANKING EVALUATION ==========")

    for item in answerable_questions:
        question = item["question"]
        expected_policy = item["expected_policy"]

        results = retrieve_policy_chunks(question, top_k=5)

        retrieved_policies = [
            result["policy_id"] for result in results
        ]

        # Find the first position of the expected policy.
        rank = next(
            (
                index
                for index, policy_id in enumerate(
                    retrieved_policies, start=1
                )
                if policy_id == expected_policy
            ),
            None
        )

        if rank is not None:
            reciprocal_ranks.append(1 / rank)

            if rank <= 1:
                hit_at_1 += 1

            if rank <= 3:
                hit_at_3 += 1

            if rank <= 5:
                hit_at_5 += 1
        else:
            reciprocal_ranks.append(0)

        print(f"\nQuestion {item['id']}: {question}")
        print("Expected policy:", expected_policy)
        print("Retrieved policies:", retrieved_policies)
        print("Expected policy rank:", rank or "Not found")

    total = len(answerable_questions)

    def percentage(value):
        return value / total * 100 if total else 0

    mrr = sum(reciprocal_ranks) / total if total else 0

    print("\n========== EVALUATION SUMMARY ==========")
    print("Total questions:", len(questions))
    print("Answerable questions:", total)
    print("Unanswerable questions:", len(unanswerable_questions))

    print(f"Hit@1: {percentage(hit_at_1):.2f}%")
    print(f"Hit@3: {percentage(hit_at_3):.2f}%")
    print(f"Hit@5: {percentage(hit_at_5):.2f}%")
    print(f"Mean Reciprocal Rank (MRR): {mrr:.4f}")

    print("\nNote: These metrics evaluate policy-level ranking,")
    print("not answer correctness or citation accuracy.")


if __name__ == "__main__":
    evaluate_retrieval()


import json
from pathlib import Path

from app.rag.answer_generator import generate_answer


BASE_DIR = Path(__file__).resolve().parent

REFERENCE_FILE = BASE_DIR / "rag_answer_quality_reference.json"
OUTPUT_FILE = BASE_DIR / "rag_answer_quality_results.json"


def evaluate_answers():
    with open(REFERENCE_FILE, "r", encoding="utf-8") as file:
        questions = json.load(file)

    results = []

    print("\n========== ANSWER QUALITY EVALUATION ==========")

    for item in questions:

        question_id = item["id"]
        question = item["question"]

        print(f"\nEvaluating Question {question_id}/16...")
        print("Question:", question)

        # Generate answer using the existing RAG pipeline
        generated_result = generate_answer(question)

        result = {
            "id": question_id,
            "question": question,
            "answerable": item["answerable"],
            "expected_sections": item["expected_sections"],
            "expected_points": item["expected_points"],
            "forbidden_claims": item["forbidden_claims"],
            "generated_answer": generated_result["answer"],
            "retrieved_sources": generated_result["sources"]
        }

        results.append(result)

        print("\nGenerated Answer:")
        print(generated_result["answer"])

        print("\nRetrieved Sources:")
        for source in generated_result["sources"]:
            print(
                f"- {source['policy_id']} | "
                f"{source['section_title']}"
            )

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4, ensure_ascii=False)

    print("\n========== EVALUATION COMPLETE ==========")
    print("Total questions evaluated:", len(results))
    print("Results saved to:", OUTPUT_FILE)


if __name__ == "__main__":
    evaluate_answers()

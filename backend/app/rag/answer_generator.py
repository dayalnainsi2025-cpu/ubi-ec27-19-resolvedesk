
import ollama

from app.rag.retriever import retrieve_policy_chunks


LLM_MODEL = "llama3.2:3b"


def assess_evidence(question, policy_context):
    """
    Determine whether the retrieved policy context
    contains sufficient evidence to answer the question.
    """

    system_prompt = """
    You are a strict but accurate policy evidence evaluator
    for an e-commerce customer support system.

    Your task is to determine whether the supplied policy
    context contains enough information to answer the
    customer's exact question.

    SUFFICIENT means the policy provides enough information
    to answer accurately, including restrictions and
    escalation requirements.

    RULES:

    1. Evaluate only the supplied policy context.
    2. Explicit policy facts are sufficient evidence.
    3. Restrictions and prohibitions are sufficient when
       they answer the customer's question.
    4. Escalation requirements are sufficient when they
       explain what happens next.
    5. Eligibility information is sufficient to explain
       whether a customer may submit a request.
    6. Multiple policy sections may collectively provide
       sufficient evidence.
    7. Do not require guaranteed approval or outcomes.
    8. Missing exact facts must be classified as insufficient.

    EXAMPLES:

    Question: How many days to report damage?
    Policy: Report within 7 calendar days.
    Decision: SUFFICIENT

    Question: Can I cancel after shipment?
    Policy: Shipped-order cancellation requests must be
    escalated for review.
    Decision: SUFFICIENT

    Question: Can AI send responses without agent review?
    Policy: Human review is required before sending.
    Decision: SUFFICIENT

    Question: Which courier will deliver my order?
    Policy: No courier name is provided.
    Decision: INSUFFICIENT

    Question: What exact date will my refund arrive?
    Policy: No specific refund date is provided.
    Decision: INSUFFICIENT

    Question: Can I receive a 20% discount?
    Policy: No such discount is mentioned.
    Decision: INSUFFICIENT

    Return exactly one word:
    SUFFICIENT or INSUFFICIENT.
    """

    user_prompt = f"""
    CUSTOMER QUESTION:
    {question}

    POLICY CONTEXT:
    {policy_context}

    Does the context directly or collectively provide
    enough evidence to answer the question?
    """

    response = ollama.chat(
        model=LLM_MODEL,
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": user_prompt
            }
        ],
        options={
            "temperature": 0
        }
    )
    print("\n========== POLICY CONTEXT DEBUG ==========")
    print("Question:", question)
    print(policy_context)
    print("==========================================")

    decision = response["message"]["content"].strip().upper()
    
    print("\n========== EVIDENCE DEBUG ==========")
    print("Question:", question)
    print("Evaluator raw response:", repr(response["message"]["content"]))
    print("Final decision:", decision)

    print("\nDEBUG - Evidence evaluator decision:", repr(decision))
    
    # Fail safely if the evaluator returns an unexpected response.
    if decision == "SUFFICIENT":
        return "SUFFICIENT"

    return "INSUFFICIENT"


def generate_answer(question):
    """Generate a policy-grounded answer with citations."""

    # Step 1: Retrieve relevant policy chunks
    retrieved_chunks = retrieve_policy_chunks(
        question,
        top_k=5
    )

    if not retrieved_chunks:
        return {
            "answer": (
                "The available policies do not contain enough "
                "information to answer this question. "
                "Please contact a human support agent."
            ),
            "sources": []
        }

    # Step 2: Prepare policy context
    context_parts = []

    for index, chunk in enumerate(retrieved_chunks, start=1):
        context_parts.append(
            f"""
            SOURCE {index}
            Policy ID: {chunk['policy_id']}
            Policy: {chunk['policy_name']}
            Section: {chunk['section_title']}
            Content:
            {chunk['chunk_text']}
            """
        )

    policy_context = "\n\n".join(context_parts)

    # Step 3: Assess evidence sufficiency
    evidence_decision = assess_evidence(
        question,
        policy_context
    )

    # Step 4: Return controlled abstention if evidence is insufficient
    if evidence_decision == "INSUFFICIENT":
        return {
            "answer": (
                "I'm sorry, but the available policies do not "
                "specify this information. Please contact our "
                "customer support team for further assistance."
            ),
            "sources": [
                {
                    "policy_id": chunk["policy_id"],
                    "policy_name": chunk["policy_name"],
                    "section_title": chunk["section_title"],
                    "similarity_score": round(
                        float(chunk["similarity_score"]), 4
                    )
                }
                for chunk in retrieved_chunks
            ]
        }

    # Step 5: Generate a grounded customer-facing answer
    system_prompt = """
    You are ResolveDesk, an AI-assisted e-commerce customer
    support assistant.

    Answer the customer's question using ONLY the supplied
    policy context.

    RULES:

    1. Answer the exact question directly.
    2. Never invent policy rules, customer information,
       timelines, approvals, or exceptions.
    3. Include relevant policy conditions and limitations.
    4. Never guarantee a refund, replacement, or compensation.
    5. Distinguish refund eligibility from refund approval.
    6. Cite policy-based statements using:
       [Policy ID, Section title]
    7. Cite only sections that support the statements.
    8. Do not claim that the system or assistant will
   perform actions that are not implemented.

    9. You may explain what information the customer
    should provide and what a human support agent
    needs to review.

    10. Never use future-tense promises such as
        "we will review", "we will process", or
        "we will contact you" unless explicitly supported.
    11. Explain when a human support agent must perform
       a required action.
    12. Do not introduce unrelated topics.
    13. Use polite, concise, professional language.
    14. Return only the customer-facing answer.
    """

    user_prompt = f"""
    CUSTOMER QUESTION:
    {question}

    RETRIEVED POLICY CONTEXT:
    {policy_context}

    Answer the customer's question using the rules above.
    """

    response = ollama.chat(
        model=LLM_MODEL,
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": user_prompt
            }
        ],
        options={
            "temperature": 0.1
        }
    )

    answer = response["message"]["content"]

    # Step 6: Return answer and source metadata
    sources = [
        {
            "policy_id": chunk["policy_id"],
            "policy_name": chunk["policy_name"],
            "section_title": chunk["section_title"],
            "similarity_score": round(
                float(chunk["similarity_score"]), 4
            )
        }
        for chunk in retrieved_chunks
    ]

    return {
        "answer": answer,
        "sources": sources
    }


if __name__ == "__main__":

    question = (
       "Can I receive a 20% discount on my next purchase because of this issue?"
    )

    result = generate_answer(question)

    print("\nCUSTOMER QUESTION:")
    print(question)

    print("\nGENERATED ANSWER:")
    print(result["answer"])

    print("\nPOLICY SOURCES:")

    for source in result["sources"]:
        print(
            f"- {source['policy_id']} | "
            f"{source['section_title']} | "
            f"Similarity: {source['similarity_score']}"
        )

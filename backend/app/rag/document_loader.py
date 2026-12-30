from pathlib import Path
import re


# Locate the policies folder from the Backend project root
PROJECT_ROOT = Path(__file__).resolve().parents[2]
POLICY_DIR = PROJECT_ROOT / "policies"


POLICY_FILES = {
    "RDSK-POL-001": "order_delivery_policy.md",
    "RDSK-POL-002": "damaged_product_policy.md",
    "RDSK-POL-003": "refund_policy.md",
    "RDSK-POL-004": "cancellation_return_policy.md",
    "RDSK-POL-005": "general_support_policy.md",
}


def split_into_chunks(text, max_chars=1200):
    """Split long text into smaller chunks without cutting paragraphs."""

    paragraphs = [
        p.strip()
        for p in text.split("\n\n")
        if p.strip()
    ]

    chunks = []
    current_chunk = ""

    for paragraph in paragraphs:
        if len(paragraph) > max_chars:
            if current_chunk:
                chunks.append(current_chunk)
                current_chunk = ""

            for i in range(0, len(paragraph), max_chars):
                chunks.append(paragraph[i:i + max_chars])

        elif len(current_chunk) + len(paragraph) + 2 <= max_chars:
            current_chunk += ("\n\n" if current_chunk else "") + paragraph

        else:
            chunks.append(current_chunk)
            current_chunk = paragraph

    if current_chunk:
        chunks.append(current_chunk)

    return chunks


def load_policy_documents():
    """Read policy files and create section-aware text chunks."""

    all_chunks = []

    for policy_id, filename in POLICY_FILES.items():
        file_path = POLICY_DIR / filename

        if not file_path.exists():
            raise FileNotFoundError(
                f"Policy document not found: {file_path}"
            )

        policy_text = file_path.read_text(encoding="utf-8")

        policy_name = filename.replace("_", " ").replace(".md", "").title()

        # Split document by Markdown section headings
        sections = re.split(r"(?m)^## ", policy_text)

        for index, section in enumerate(sections):
            section = section.strip()

            if not section:
                continue

            if index == 0:
                section_title = "Introduction"
                section_content = section
            else:
                lines = section.split("\n", 1)
                section_title = lines[0].strip()
                section_content = lines[1].strip() if len(lines) > 1 else ""

            for chunk in split_into_chunks(section_content):
                all_chunks.append({
                    "policy_id": policy_id,
                    "policy_name": policy_name,
                    "section_title": section_title,
                    "chunk_text": chunk
                })

    return all_chunks


if __name__ == "__main__":
    chunks = load_policy_documents()

    print("Policy documents loaded successfully!")
    print("Total chunks:", len(chunks))

    for chunk in chunks[:3]:
        print("\nPolicy:", chunk["policy_id"])
        print("Section:", chunk["section_title"])
        print("Text:", chunk["chunk_text"][:200])
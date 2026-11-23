
import argparse
import json
import logging
from pathlib import Path

from src.extractor import DocumentExtractor


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def main():

    parser = argparse.ArgumentParser(
        description="Structured LLM Document Extractor"
    )

    parser.add_argument(
        "--type",
        choices=["resume", "invoice"],
        required=True
    )

    parser.add_argument(
        "--input",
        required=True
    )

    parser.add_argument(
        "--output",
        default="data/output/result.json"
    )

    args = parser.parse_args()

    input_path = Path(args.input)
    output_path = Path(args.output)

    if not input_path.exists():
        raise FileNotFoundError(
            f"Input file not found: {input_path}"
        )

    document_text = input_path.read_text(
        encoding="utf-8"
    )

    extractor = DocumentExtractor()

    if args.type == "resume":
        result = extractor.extract_resume(document_text)
    else:
        result = extractor.extract_invoice(document_text)

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    output_path.write_text(
        json.dumps(
            result.model_dump(),
            indent=4,
            ensure_ascii=False
        ),
        encoding="utf-8"
    )

    logging.info("Extraction completed successfully")
    logging.info("Output saved to %s", output_path)


if __name__ == "__main__":
    main()

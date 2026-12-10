
import re
from pathlib import Path
from collections import Counter


ROOT = Path(__file__).resolve().parent.parent
REQUIREMENTS_DIR = ROOT / "docs" / "requirements"

SOURCES = {
    "FR": ("SRS.md", 50),
    "NFR": ("SRS.md", 25),
    "BR": ("SRS.md", 10),
    "ACL": ("role-permission-matrix.md", 12),
    "US": ("user-stories.md", 30),
    "AC": ("acceptance-criteria.md", 50),
}

ID_PATTERN = re.compile(
    r"\b(?:NFR|ACL|FR|BR|US|AC)-\d{3}\b"
)


def extract_definitions(content, prefix):
    pattern = (
        rf"(?m)^\s*(?:\|\s*|-\s+|###\s+)"
        rf"({prefix}-\d{{3}})(?=\s|\||:|$)"
    )

    return re.findall(pattern, content)


def validate_requirements():
    errors = []
    defined_ids = set()

    print("=" * 65)
    print("ENTERPRISEHUB REQUIREMENTS VALIDATION")
    print("=" * 65)

    for prefix, (filename, expected_count) in SOURCES.items():

        file_path = REQUIREMENTS_DIR / filename

        if not file_path.exists():
            errors.append(f"Missing file: {filename}")
            continue

        content = file_path.read_text(encoding="utf-8-sig")

        identifiers = extract_definitions(content, prefix)
        unique_ids = set(identifiers)

        duplicates = [
            identifier
            for identifier, count in Counter(identifiers).items()
            if count > 1
        ]

        expected_ids = {
            f"{prefix}-{number:03d}"
            for number in range(1, expected_count + 1)
        }

        missing_ids = expected_ids - unique_ids
        unexpected_ids = unique_ids - expected_ids

        defined_ids.update(unique_ids)

        passed = (
            not duplicates
            and not missing_ids
            and not unexpected_ids
        )

        status = "PASS" if passed else "FAIL"

        print(
            f"[{status}] {prefix}: "
            f"{len(unique_ids)}/{expected_count}"
        )

        if duplicates:
            errors.append(
                f"Duplicate definitions: {duplicates}"
            )

        if missing_ids:
            errors.append(
                f"Missing IDs: {sorted(missing_ids)}"
            )

        if unexpected_ids:
            errors.append(
                f"Unexpected IDs: {sorted(unexpected_ids)}"
            )

    print("-" * 65)
    print("REFERENCE VALIDATION")
    print("-" * 65)

    for file_path in sorted(REQUIREMENTS_DIR.glob("*.md")):

        content = file_path.read_text(encoding="utf-8-sig")

        references = set(ID_PATTERN.findall(content))

        invalid_references = references - defined_ids

        if invalid_references:
            print(f"[FAIL] {file_path.name}")

            errors.append(
                f"{file_path.name}: Undefined references "
                f"{sorted(invalid_references)}"
            )
        else:
            print(f"[PASS] {file_path.name}")

    print("=" * 65)
    print(f"Total unique identifiers: {len(defined_ids)}")
    print(f"Total errors: {len(errors)}")

    if errors:
        print("\nVALIDATION ERRORS:")

        for error in errors:
            print(f"- {error}")

        print("\nVALIDATION FAILED")

        return 1

    print("\nALL CHECKS PASSED")

    return 0


if __name__ == "__main__":
    raise SystemExit(validate_requirements())

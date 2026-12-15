import ast
import csv
import hashlib
import json
import os
import re
import struct
import tomllib
import unittest
from pathlib import Path
from urllib.parse import unquote

import fitz


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK_PATH = REPOSITORY_ROOT / "notebooks" / "python_data_analysis.ipynb"
ASSIGNMENT_PATH = REPOSITORY_ROOT / "notebooks" / "python_data_analysis_assignment.ipynb"
PRESENTATION_PATH = REPOSITORY_ROOT / "presentation" / "analyse_des_fahrzeugdatensatzes.pdf"
METRICS_PATH = REPOSITORY_ROOT / "results" / "metrics.json"
EXPECTED_SOURCE_NOTEBOOK_SHA256 = (
    "c798d54e78a659b833d131c93f18a5c90a8de9ac68f54a34f3fc1a8673455051"
)
EXPECTED_SOURCE_ASSIGNMENT_SHA256 = (
    "df417cf8e7465ead73c1cbf037e0fe9c372e2b7ad9f42a2ed7882087d69fc611"
)
EXPECTED_SOURCE_PRESENTATION_SHA256 = (
    "f9ba77808e79b73c186bbc328913a5ed078bebb8e970eed797e125d7537e2ddf"
)
EXPECTED_PRESENTATION_TEXT_SHA256 = [
    "3471d86f38942dc00db70fa33656a7506c507294103c610c2999915b97c0c1a4",
    "62776f5d5ae578f6c70a4673aa676075024ee7ae919da1e9af061a186e2142b5",
    "5f86afda434692bab32e085f7940242eae88727a8418df24fbbfe9c77cf12d9c",
    "171e1733e105bb8b7ca57e5c1ae37467e6fabd09c04494f3b6c4ae558d68ca0e",
    "14c6752d726435ebb20b260d8f4c040324b667898e5f9b922194adac977c5068",
    "b9b621fc7a3c4cdd1f4359613cd14345bcbe337ea6f7bec00b4a98ea7e81c2b1",
    "d10e9bdf0aef65022916d1a31a0adda5bba7869a21eb93222740f683b24a0a10",
    "8b44a4fc76093694ee0b2e7a6a0791727cfd108287a78d9841a839c04e02fdaf",
    "ad7d9175be7319bed6b95f432553874699c6e558b7a440657e776c84fd9e7029",
]
EXPECTED_PUBLIC_PATHS = {
    ".github/workflows/tests.yml",
    ".gitattributes",
    ".gitignore",
    "LICENSE",
    "README.md",
    ".python-version",
    "pyproject.toml",
    "uv.lock",
    "data/README.md",
    "notebooks/python_data_analysis.ipynb",
    "notebooks/python_data_analysis_assignment.ipynb",
    "presentation/analyse_des_fahrzeugdatensatzes.pdf",
    "results/average_msrp_by_vehicle_size.png",
    "results/city_mpg_distribution.png",
    "results/correlation_kendall.csv",
    "results/correlation_kendall.png",
    "results/correlation_pearson.csv",
    "results/correlation_pearson.png",
    "results/correlation_spearman.csv",
    "results/correlation_spearman.png",
    "results/descriptive_statistics.csv",
    "results/engine_hp_vs_msrp.png",
    "results/grouped_vehicle_summary.csv",
    "results/metrics.json",
    "results/msrp_by_driven_wheels.png",
    "tests/test_repository_contract.py",
}


def notebook_source(cell):
    source = cell.get("source", "")
    return "".join(source) if isinstance(source, list) else str(source)


def repository_files():
    for root, directories, filenames in os.walk(REPOSITORY_ROOT):
        directories[:] = [d for d in directories if d not in {".git", "__pycache__", ".pytest_cache"}]
        if Path(root) == REPOSITORY_ROOT:
            directories[:] = [d for d in directories if d != ".venv" and not d.startswith(".venv.")]
        yield from (Path(root) / name for name in filenames)


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def notebook_code_sha256(notebook):
    code_source = "\n\x1e\n".join(
        notebook_source(cell)
        for cell in notebook["cells"]
        if cell.get("cell_type") == "code"
    )
    return hashlib.sha256(code_source.encode("utf-8")).hexdigest()


def notebook_outputs_sha256(notebook):
    outputs = [
        cell.get("outputs", [])
        for cell in notebook["cells"]
        if cell.get("cell_type") == "code"
    ]
    payload = json.dumps(outputs, ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


class PortfolioRepositoryContractTests(unittest.TestCase):
    def test_required_public_structure_exists_and_private_artifacts_are_absent(self):
        files = list(repository_files())
        published_paths = {
            path.relative_to(REPOSITORY_ROOT).as_posix()
            for path in files
        }
        self.assertEqual(published_paths, EXPECTED_PUBLIC_PATHS)

        forbidden_names = {
            "Bewertung.txt",
            "Canva_Link.txt",
            "Colab_Link_Guy.txt",
            "Python_DA_Project_Aufgabenstellung.ipynb",
            "Analyse_des_Fahrzeugdatensatzes.pdf",
            "data.csv",
            "cars_cleaned_english.csv",
            "cars_cleaned_german.csv",
        }
        self.assertTrue(forbidden_names.isdisjoint(path.name for path in files))

        data_files = sorted(path.name for path in (REPOSITORY_ROOT / "data").iterdir())
        self.assertEqual(data_files, ["README.md"])
        result_csvs = [path for path in files if path.suffix == ".csv"]
        self.assertTrue(result_csvs)
        self.assertTrue(all(path.parent.name == "results" for path in result_csvs))

    def test_notebooks_preserve_code_and_outputs_while_generalizing_private_metadata(self):
        metrics = json.loads(METRICS_PATH.read_text(encoding="utf-8"))
        contracts = {
            NOTEBOOK_PATH: {
                "source_sha256": EXPECTED_SOURCE_NOTEBOOK_SHA256,
                "cells": 72,
                "code_cells": 30,
                "markdown_cells": 42,
                "executed_code_cells": 0,
                "stored_outputs": 35,
                "code_sha256": "350e7a201046f09d10ed646345c00e83adf3afe7765c5cde0472450899a4d37a",
                "outputs_sha256": "50430e5831f39990bca89c2d12f4c50f6382df1a7563a4e8abc6fde74e00d7f0",
                "generalized_users": 26,
            },
            ASSIGNMENT_PATH: {
                "source_sha256": EXPECTED_SOURCE_ASSIGNMENT_SHA256,
                "cells": 47,
                "code_cells": 21,
                "markdown_cells": 26,
                "executed_code_cells": 6,
                "stored_outputs": 41,
                "code_sha256": "002858d502fce4f9e65dabddb6d89738c4c36459a7bc8688521c9432508a4e05",
                "outputs_sha256": "9c182574b63e32414c684243b4a308bd0f1750425d75fa5be15d9dfd269558e2",
                "generalized_users": 21,
            },
        }
        for path, expected in contracts.items():
            with self.subTest(path=path.name):
                notebook = json.loads(path.read_text(encoding="utf-8"))
                self.assertNotIn("authorship_tag", notebook["metadata"]["colab"])
                for index, cell in enumerate(notebook["cells"]):
                    with self.subTest(cell=index):
                        self.assertNotIn("user_tz", cell.get("metadata", {}).get("executionInfo", {}))
                code_cells = [cell for cell in notebook["cells"] if cell.get("cell_type") == "code"]
                users = [
                    cell.get("metadata", {}).get("executionInfo", {}).get("user")
                    for cell in notebook["cells"]
                ]
                users = [user for user in users if user]
                sources = "\n".join(notebook_source(cell) for cell in notebook["cells"])

                self.assertEqual(notebook["nbformat"], 4)
                self.assertEqual(len(notebook["cells"]), expected["cells"])
                self.assertEqual(len(code_cells), expected["code_cells"])
                self.assertEqual(
                    sum(cell.get("cell_type") == "markdown" for cell in notebook["cells"]),
                    expected["markdown_cells"],
                )
                self.assertEqual(
                    sum(cell.get("execution_count") is not None for cell in code_cells),
                    expected["executed_code_cells"],
                )
                self.assertEqual(sum(len(cell.get("outputs", [])) for cell in code_cells), expected["stored_outputs"])
                self.assertEqual(notebook_code_sha256(notebook), expected["code_sha256"])
                self.assertEqual(notebook_outputs_sha256(notebook), expected["outputs_sha256"])
                self.assertEqual(len(users), expected["generalized_users"])
                self.assertEqual(
                    users,
                    [{"displayName": "Projektteam", "userId": "redacted"}] * len(users),
                )
                self.assertNotIn("drive." + "google.com/file/", sources)
                self.assertEqual(sources.count("Privater Google-Drive-Link entfernt"), 1)

        final_notebook = json.loads(NOTEBOOK_PATH.read_text(encoding="utf-8"))
        provenance = final_notebook["metadata"]["colab"]["provenance"]
        self.assertEqual([item.get("file_id") for item in provenance], ["redacted"])
        self.assertEqual(
            metrics["notebooks"],
            {
                "analysis": {
                    "file": "notebooks/python_data_analysis.ipynb",
                    "source_sha256": EXPECTED_SOURCE_NOTEBOOK_SHA256,
                    "public_sha256": sha256(NOTEBOOK_PATH),
                    "code_source_sha256": contracts[NOTEBOOK_PATH]["code_sha256"],
                    "outputs_sha256": contracts[NOTEBOOK_PATH]["outputs_sha256"],
                },
                "assignment": {
                    "file": "notebooks/python_data_analysis_assignment.ipynb",
                    "source_sha256": EXPECTED_SOURCE_ASSIGNMENT_SHA256,
                    "public_sha256": sha256(ASSIGNMENT_PATH),
                    "code_source_sha256": contracts[ASSIGNMENT_PATH]["code_sha256"],
                    "outputs_sha256": contracts[ASSIGNMENT_PATH]["outputs_sha256"],
                },
            },
        )

    def test_analysis_notebook_exceptions_and_publication_audit_do_not_drift(self):
        notebook = json.loads(NOTEBOOK_PATH.read_text(encoding="utf-8"))
        metrics = json.loads(METRICS_PATH.read_text(encoding="utf-8"))
        outputs = [
            (cell_index, output)
            for cell_index, cell in enumerate(notebook["cells"])
            for output in cell.get("outputs", [])
        ]
        errors = [output for _, output in outputs if output.get("output_type") == "error"]
        stderr = [
            (cell_index, output)
            for cell_index, output in outputs
            if output.get("output_type") == "stream" and output.get("name") == "stderr"
        ]
        notebook_text = NOTEBOOK_PATH.read_text(encoding="utf-8")

        self.assertEqual([output.get("ename") for output in errors], ["KeyboardInterrupt"])
        self.assertEqual([cell_index for cell_index, _ in stderr], [38, 51])
        self.assertEqual(notebook_text.count("/tmp/ipython-input-"), 3)
        self.assertEqual(
            metrics["publication_audit"],
            {
                "notebooks_sanitized": True,
                "private_drive_links_generalized": 2,
                "execution_users_generalized": 47,
                "colab_file_ids_generalized": 1,
                "notebook_code_sources_unchanged": True,
                "notebook_output_payloads_unchanged": True,
                "presentation_metadata_generalized": True,
                "presentation_page_renders_unchanged": True,
                "analysis_error_output_count": 1,
                "analysis_stderr_output_count": 2,
                "analysis_colab_temp_path_count": 3,
                "analysis_row_level_output_cells": [7, 38, 39],
            },
        )

    def test_presentation_is_included_with_neutral_metadata_and_source_page_renders(self):
        metrics = json.loads(METRICS_PATH.read_text(encoding="utf-8"))
        data = PRESENTATION_PATH.read_bytes()
        presentation = metrics["presentation"]
        author_match = re.search(rb"/Author\s*\(([^)]*)\)", data)

        self.assertEqual(fitz.__version__, "1.27.2.3")
        fitz.TOOLS.mupdf_display_errors(False)
        with fitz.open(PRESENTATION_PATH) as document:
            rendered_pages = [
                hashlib.sha256(
                    page.get_pixmap(
                        matrix=fitz.Matrix(1, 1),
                        colorspace=fitz.csRGB,
                        alpha=False,
                    ).samples
                ).hexdigest()
                for page in document
            ]
            extracted_text = [page.get_text("text") for page in document]
            extracted_text_hashes = [
                hashlib.sha256(text.encode("utf-8")).hexdigest()
                for text in extracted_text
            ]
            links = [link for page in document for link in page.get_links()]

        self.assertTrue(data.startswith(b"%PDF-"))
        self.assertEqual(len(re.findall(rb"/Type\s*/Page(?!s)\b", data)), 9)
        self.assertIsNotNone(author_match)
        self.assertEqual(author_match.group(1), b"Projektteam")
        self.assertNotIn(b"drive." + b"google.com", data.lower())
        self.assertEqual(presentation["file"], "presentation/analyse_des_fahrzeugdatensatzes.pdf")
        self.assertEqual(presentation["source_sha256"], EXPECTED_SOURCE_PRESENTATION_SHA256)
        self.assertEqual(presentation["public_sha256"], hashlib.sha256(data).hexdigest())
        self.assertEqual(presentation["pages"], 9)
        self.assertEqual(presentation["hidden_author"], "Projektteam")
        self.assertTrue(presentation["visible_team_attribution_preserved"])
        self.assertEqual(links, [])
        self.assertTrue(
            all(
                name in extracted_text[0]
                for name in ("Claudia Tagbo", "Matthias Diekmann", "Sadiq Qais")
            )
        )
        self.assertEqual(
            rendered_pages,
            [
                "9825e96f8ab118a3e066fd1f0ed19f4c463e9956a097e59fc5a61cf1bbf8cfe0",
                "339a2663ccca71e741582efae694c0118b35896a61f15f63a0c5e0948cb3c84e",
                "e16a0f4b2d88abbe4775fe385a4d9472f74ae826b2bb159d518b60090e22c609",
                "95299cf058ab949058163c2f06af0d51347a7ec57ea523b4f80018acbae6cf93",
                "f567a9881d05eae064684e563441e5b117f72f3343170bc600dbaaef5ee721be",
                "c9d9dca14b35e91144872fc0ab86d5638c791c90bf414cda0672db2d469948bf",
                "c8207705ef50a6c103fc88432ddfbfe5305aa426ce48cd47dec0997dd9619179",
                "cc6760fe9632395342b6b7a795ef2c458f86645c1f0b7d59fc9f7d66fbc07d2c",
                "157edeb6349044637e6596308f88c56ae6be86e6a69be285970c9a324325090d",
            ],
        )
        self.assertEqual(presentation["render_sha256_rgb_72dpi"], rendered_pages)
        self.assertEqual(extracted_text_hashes, EXPECTED_PRESENTATION_TEXT_SHA256)
        self.assertEqual(presentation["text_sha256_utf8"], extracted_text_hashes)

    def test_aggregated_metrics_and_csv_results_are_consistent(self):
        metrics = json.loads(METRICS_PATH.read_text(encoding="utf-8"))
        self.assertEqual(
            metrics["dataset"],
            {
                "source_rows": 11914,
                "analyzed_rows": 11090,
                "columns_after_feature_engineering": 18,
                "year_min": 1995,
                "year_max": 2017,
                "manufacturers": 48,
                "msrp_min": 2000.0,
                "msrp_max": 2065902.0,
            },
        )

        with (REPOSITORY_ROOT / "results" / "descriptive_statistics.csv").open(
            encoding="utf-8", newline=""
        ) as handle:
            descriptive = {row["statistic"]: row for row in csv.DictReader(handle)}
        self.assertAlmostEqual(float(descriptive["mean"]["engine_hp"]), 256.527322, places=6)
        self.assertAlmostEqual(float(descriptive["median"]["msrp"]), 31302.5, places=6)
        self.assertAlmostEqual(float(descriptive["std"]["city_mpg"]), 9.222982, places=6)

        matrix_files = {
            "pearson": "correlation_pearson.csv",
            "spearman": "correlation_spearman.csv",
            "kendall": "correlation_kendall.csv",
        }
        for method, filename in matrix_files.items():
            with self.subTest(method=method):
                with (REPOSITORY_ROOT / "results" / filename).open(
                    encoding="utf-8", newline=""
                ) as handle:
                    rows = list(csv.DictReader(handle))
                by_variable = {row["variable"]: row for row in rows}
                self.assertEqual(len(rows), 5)
                for variable in by_variable:
                    self.assertEqual(float(by_variable[variable][variable]), 1.0)
                    for other in by_variable:
                        self.assertEqual(
                            float(by_variable[variable][other]),
                            float(by_variable[other][variable]),
                        )
                self.assertEqual(
                    float(by_variable["engine_hp"]["msrp"]),
                    metrics["key_correlations"][method]["engine_hp_vs_msrp"],
                )
                self.assertEqual(
                    float(by_variable["city_mpg"]["highway_mpg"]),
                    metrics["key_correlations"][method]["city_vs_highway_mpg"],
                )

        with (REPOSITORY_ROOT / "results" / "grouped_vehicle_summary.csv").open(
            encoding="utf-8", newline=""
        ) as handle:
            grouped_rows = list(csv.DictReader(handle))
        self.assertEqual(len(grouped_rows), 57)
        self.assertEqual(
            set(grouped_rows[0]),
            {"driven_wheels", "vehicle_size", "engine_cylinders", "mean_msrp", "mean_popularity"},
        )

    def test_result_images_are_valid_pngs_and_match_the_manifest(self):
        metrics = json.loads(METRICS_PATH.read_text(encoding="utf-8"))
        manifest = metrics["result_images"]
        self.assertEqual(len(manifest), 7)
        for filename, expected_hash in manifest.items():
            with self.subTest(filename=filename):
                path = REPOSITORY_ROOT / "results" / filename
                data = path.read_bytes()
                self.assertTrue(data.startswith(b"\x89PNG\r\n\x1a\n"))
                width, height = struct.unpack(">II", data[16:24])
                self.assertGreater(width, 0)
                self.assertGreater(height, 0)
                self.assertEqual(hashlib.sha256(data).hexdigest(), expected_hash)

    def test_requirements_cover_notebook_imports_with_reproducibility_pins(self):
        notebook = json.loads(NOTEBOOK_PATH.read_text(encoding="utf-8"))
        imported = set()
        for cell in notebook["cells"]:
            if cell.get("cell_type") != "code":
                continue
            try:
                tree = ast.parse(notebook_source(cell))
            except SyntaxError:
                continue
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    imported.update(alias.name.split(".")[0] for alias in node.names)
                elif isinstance(node, ast.ImportFrom) and node.module:
                    imported.add(node.module.split(".")[0])

        project = tomllib.loads((REPOSITORY_ROOT / "pyproject.toml").read_text(encoding="utf-8"))
        requirements = dict(pin.split("==") for pin in project["project"]["dependencies"])
        dev = dict(pin.split("==") for pin in project["dependency-groups"]["dev"])

        self.assertEqual(
            {name.lower() for name in imported} - {"google"},
            set(requirements) - {"scipy"},
        )
        self.assertEqual(
            requirements,
            {
                "ipython": "8.30.0",
                "matplotlib": "3.10.0",
                "numpy": "2.0.2",
                "pandas": "2.2.2",
                "seaborn": "0.13.2",
                "scipy": "1.15.3",
            },
        )
        self.assertEqual(dev["PyMuPDF"], "1.27.2.3")

    def test_public_text_has_no_secrets_local_paths_or_extra_private_links(self):
        secret_patterns = {
            "AWS access key": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
            "GitHub token": re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}\b"),
            "OpenAI key": re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b"),
            "private key": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
        }
        drive_domain = "drive." + "google.com"
        numeric_google_user = re.compile(r'"userId"\s*:\s*"\d')
        opaque_colab_file_id = re.compile(r'"file_id"\s*:\s*"[A-Za-z0-9_-]{15,}"')
        local_user_path = "C:" + "\\Users\\"
        archive_marker = "FINAL_" + "FORTBILDUNG"
        findings = []
        for path in repository_files():
            try:
                text = path.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue
            relative = path.relative_to(REPOSITORY_ROOT).as_posix()
            if local_user_path in text or archive_marker in text:
                findings.append(f"{relative}: local path")
            if drive_domain in text:
                findings.append(f"{relative}: private Drive link")
            if numeric_google_user.search(text):
                findings.append(f"{relative}: numeric Google user ID")
            if opaque_colab_file_id.search(text):
                findings.append(f"{relative}: opaque Colab file ID")
            for label, pattern in secret_patterns.items():
                if pattern.search(text):
                    findings.append(f"{relative}: {label}")
        self.assertEqual(findings, [])

    def test_local_readme_links_resolve(self):
        readme = (REPOSITORY_ROOT / "README.md").read_text(encoding="utf-8")
        links = re.findall(r"!?\[[^\]]*\]\(([^)]+)\)", readme)
        broken = []
        for target in links:
            target = target.strip().strip("<>")
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            local_target = unquote(target.split("#", maxsplit=1)[0])
            if local_target and not (REPOSITORY_ROOT / local_target).exists():
                broken.append(target)
        self.assertEqual(broken, [])


if __name__ == "__main__":
    unittest.main()

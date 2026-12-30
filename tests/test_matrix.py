import json
import tempfile
import unittest
from pathlib import Path

from fastq_classifier.matrix import read_matrix_read_pairs


class ReadMatrixReadPairsTests(unittest.TestCase):
    def test_reads_positive_read_pair_count(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            matrix_dir = Path(temporary_directory)
            (matrix_dir / "matrix.json").write_text(
                json.dumps({"read_pairs": 25_000}),
                encoding="utf-8",
            )

            self.assertEqual(read_matrix_read_pairs(matrix_dir), 25_000)

    def test_rejects_non_object_metadata(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            matrix_dir = Path(temporary_directory)
            metadata_path = matrix_dir / "matrix.json"

            for metadata in ("[]", "null", "25"):
                with self.subTest(metadata=metadata):
                    metadata_path.write_text(metadata, encoding="utf-8")
                    with self.assertRaisesRegex(ValueError, "must be a JSON object"):
                        read_matrix_read_pairs(matrix_dir)

    def test_rejects_missing_or_invalid_read_pair_count(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            matrix_dir = Path(temporary_directory)
            metadata_path = matrix_dir / "matrix.json"

            for read_pairs in (None, 0, -1, True, 25.0, "25000"):
                with self.subTest(read_pairs=read_pairs):
                    metadata_path.write_text(
                        json.dumps({"read_pairs": read_pairs}),
                        encoding="utf-8",
                    )
                    with self.assertRaisesRegex(
                        ValueError,
                        "must contain a positive integer read_pairs",
                    ):
                        read_matrix_read_pairs(matrix_dir)


if __name__ == "__main__":
    unittest.main()

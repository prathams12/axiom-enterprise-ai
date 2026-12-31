"""Unit tests for AXIOM workload capacity estimation."""

import unittest

from tools.capacity import WorkloadConfig, estimate_capacity


class TestCapacityEstimation(unittest.TestCase):
    """Validate workload calculations and input handling."""

    def test_enterprise_workload(self) -> None:
        config = WorkloadConfig(
            documents=100_000,
            chunks_per_document=50,
            embedding_dimensions=384,
        )

        result = estimate_capacity(config)

        self.assertEqual(result.total_chunks, 5_000_000)
        self.assertEqual(result.vector_bytes, 7_680_000_000)
        self.assertAlmostEqual(result.storage_gb, 7.68)

    def test_small_workload(self) -> None:
        config = WorkloadConfig(
            documents=10,
            chunks_per_document=5,
            embedding_dimensions=384,
        )

        result = estimate_capacity(config)

        self.assertEqual(result.total_chunks, 50)
        self.assertEqual(result.vector_bytes, 76_800)

    def test_float16_storage(self) -> None:
        config = WorkloadConfig(
            documents=100_000,
            chunks_per_document=50,
            embedding_dimensions=384,
            bytes_per_dimension=2,
        )

        result = estimate_capacity(config)

        self.assertAlmostEqual(result.storage_gb, 3.84)

    def test_negative_document_count(self) -> None:
        with self.assertRaises(ValueError):
            WorkloadConfig(-1, 50, 384)

    def test_zero_embedding_dimensions(self) -> None:
        with self.assertRaises(ValueError):
            WorkloadConfig(100, 50, 0)

    def test_invalid_parameter_type(self) -> None:
        with self.assertRaises(TypeError):
            WorkloadConfig(100.5, 50, 384)

    def test_boolean_parameter(self) -> None:
        with self.assertRaises(TypeError):
            WorkloadConfig(True, 50, 384)


if __name__ == "__main__":
    unittest.main()

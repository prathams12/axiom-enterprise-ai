"""Estimate vector storage requirements for AXIOM."""

from dataclasses import dataclass

@dataclass(frozen=True,slots=True)
class WorkloadConfig:
    """Define the workload used for capacity estimation"""

    documents: int
    chunks_per_document: int
    embedding_dimensions: int
    bytes_per_dimension: int = 4

    def __post_init__(self) -> None:
        """Reject invalid workload parameters."""

        parameters = {
            "documents": self.documents,
            "chunks_per_document": self.chunks_per_document,
            "embedding_dimensions": self.embedding_dimensions,
            "bytes_per_dimension": self.bytes_per_dimension,
        }

        for name, value in parameters.items():
            if type(value) is not int:
                raise TypeError(f"{name} must be an integer")
            if value<=0:
                raise ValueError(f"{name} must be positive")

@dataclass(frozen=True,slots=True)
class CapacityEstimate:
    """Represent Calculated vector storage Requirements."""

    total_chunks: int
    vector_bytes: int

    @property
    def storage_gb(self) -> float:
        return self.vector_bytes / 1_000_000_000

    @property
    def storage_gib(self) -> float:
        return self.vector_bytes / (1024**3)

def estimate_capacity(config: WorkloadConfig) -> CapacityEstimate:
    """Calculate raw vector capacity without index overhead"""

    total_chunks = config.documents * config.chunks_per_document

    vector_bytes = (
        total_chunks
        * config.embedding_dimensions
        * config.bytes_per_dimension
    )

    return CapacityEstimate(
        total_chunks=total_chunks,
        vector_bytes=vector_bytes,
    )

def main() -> None:
    """Display the initial enterprise workload estimate."""

    config = WorkloadConfig(
        documents=100_000,
        chunks_per_document=50,
        embedding_dimensions=384,
    )

    estimate = estimate_capacity(config)

    print("AXIOM Workload Capacity Estimate")
    print(f"Documents: {config.documents}")
    print(f"Total Chunks: {estimate.total_chunks}")
    print(f"Embedding Dimensions: {config.embedding_dimensions}")
    print(f"Raw Vector Bytes: {estimate.vector_bytes}")
    print(f"Raw Vector Storage (gb): {estimate.storage_gb:.2f} GB")
    print(f"Raw Vector Storage (gib): {estimate.storage_gib:.2f} GiB")

if __name__=="__main__":
    main()


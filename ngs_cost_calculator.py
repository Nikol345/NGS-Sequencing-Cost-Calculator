def calculate_sample_cost(genome_size_mb: float, depth: float, cost_per_gb: float) -> tuple[float, float]:
    """Return (required_gb, total_cost) for a single sequencing sample."""
    total_data_mb = genome_size_mb * depth
    required_gb = total_data_mb / 1000.0
    total_cost = required_gb * cost_per_gb
    return required_gb, total_cost


def evaluate_discount_tier(total_cost: float) -> str:
    """Return discount eligibility message based on single-project cost thresholds."""
    if total_cost > 1000:
        return "Eligible for a 10% discount (cost > 1000)."
    if 100 <= total_cost <= 1000:
        return "Not eligible for a 10% discount (100 <= cost <= 1000)."
    return "Project size is below the standard discount threshold (cost < 100)."


def run_single_sample_estimator() -> None:
    """Interactive mode for a single genome sequencing estimate (default: 15 EUR/Gb)."""
    print("\n--- Single-Sample Sequencing Estimator ---")
    cost_per_gb = 15.0
    genome_size_mb = float(input("What is the genome size in Megabases (Mb)?: "))
    depth = float(input("What is the required sequencing depth (x)?: "))

    required_gb, total_cost = calculate_sample_cost(genome_size_mb, depth, cost_per_gb)

    print(f"Genome size: {genome_size_mb} Mb | Sequencing depth: {depth}x")
    print(f"Required data: {required_gb:.3f} Gb (at {cost_per_gb:.2f} EUR/Gb)")
    print(f"Estimated total cost: EUR {total_cost:.3f}")
    print(evaluate_discount_tier(total_cost))


def run_multi_sample_calculator() -> None:
    """Interactive mode for calculating total cost across multiple samples."""
    print("\n--- Multi-Sample Bio-Project Cost Calculator ---")
    price_per_gb = float(input("How much does sequencing cost per Gb (EUR)?: "))
    num_samples = int(input("How many samples are in this project?: "))

    grand_total = 0.0
    for sample_idx in range(1, num_samples + 1):
        print(f"\nSample {sample_idx}")
        size_mb = float(input("What is the genome size (Mb)?: "))
        required_depth = float(input("What is the required depth (x)?: "))

        _, sample_cost = calculate_sample_cost(size_mb, required_depth, price_per_gb)
        grand_total += sample_cost
        print(f"Sample {sample_idx} cost: EUR {sample_cost:.2f}")

    print(f"\nTotal project cost: EUR {grand_total:.2f}")


def main() -> None:
    print("Welcome to the NGS Sequencing Cost Calculator")
    print("1. Single-sample estimator (fixed 15 EUR/Gb + discount check)")
    print("2. Multi-sample project calculator (custom cost/Gb)")
    choice = input("Choose mode (1 or 2): ").strip()

    if choice == "1":
        run_single_sample_estimator()
    elif choice == "2":
        run_multi_sample_calculator()
    else:
        print("Invalid selection. Please run again and choose 1 or 2.")


if __name__ == "__main__":
    main()
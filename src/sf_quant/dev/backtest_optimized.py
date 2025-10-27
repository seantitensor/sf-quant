import polars as pl
import sf_quant as sfq
import sf_quant.optimizer as sfo
import sf_quant.backtester as sfb
import psutil
import os

def print_memory_usage(stage=""):
    """Print current memory usage"""
    process = psutil.Process(os.getpid())
    mem_info = process.memory_info()
    print(f"[{stage}] Memory usage: {mem_info.rss / 1024 / 1024 / 1024:.2f} GB")

def task_backtest_sf(price_filter: pl.DataFrame, n_cpus: int = 4) -> pl.DataFrame:
    """
    Compute the optimal portfolio weights using the `sf_quant` package.

    Args:
        price_filter (pl.DataFrame): Data frame containing barrid, date, specific_risk, momentum, score, and alpha columns.
        n_cpus (int): Number of CPUs to use for parallel processing. Default is 4.

    Returns:
        pl.DataFrame: Data frame containing barrid, date, and weight columns.
    """
    constraints = [
        sfo.FullInvestment(),
        sfo.LongOnly(),
        sfo.NoBuyingOnMargin(),
        sfo.UnitBeta()
    ]

    print(f"Starting backtest with {n_cpus} CPUs")
    print_memory_usage("Before backtest")

    result = sfb.backtest_parallel(
        data=price_filter,
        constraints=constraints,
        gamma=10,
        n_cpus=n_cpus
    )

    print_memory_usage("After backtest")
    return result


if __name__ == "__main__":
    print("Starting backtest script")
    print_memory_usage("Start")

    # Load the price filter data from a Parquet file
    print("Loading data from parquet file...")
    price_filter = pl.read_parquet('/home/stiten/Documents/sf-quant-labs/labs/momentum.parquet')
    print(f"Loaded DataFrame with shape: {price_filter.shape}")
    print_memory_usage("After loading data")

    # Compute the optimal portfolio weights
    # Using 6 CPUs to leave some headroom (you have 8 allocated)
    weights_sf = task_backtest_sf(price_filter, n_cpus=6)

    print("Saving results...")
    weights_sf.write_parquet('/home/stiten/Documents/sf-quant-labs/labs/mom_weights.parquet')
    print_memory_usage("After saving")

    print("Backtest completed successfully!")
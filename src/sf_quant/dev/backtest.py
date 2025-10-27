import polars as pl
import sf_quant as sfq
import sf_quant.optimizer as sfo
import sf_quant.backtester as sfb

def task_backtest_sf(price_filter: pl.DataFrame) -> pl.DataFrame:
    """ 
    Compute the optimal portfolio weights using the `sf_quant` package.

    Args:
        price_filter (pl.DataFrame): Data frame containing barrid, date, specific_risk, momentum, score, and alpha columns.

    Returns:
        pl.DataFrame: Data frame containing barrid, date, and weight columns.
    """
    constraints = [
        sfo.FullInvestment(),
        sfo.LongOnly(),
        sfo.NoBuyingOnMargin(),
        sfo.UnitBeta()
    ]

    return sfb.backtest_parallel(
        data=price_filter,
        constraints=constraints,
        gamma=10,
        n_cpus=8
    )


if __name__ == "__main__":
    # Load the price filter data from a Parquet file
    price_filter = pl.read_parquet('/home/stiten/Documents/sf-quant-labs/labs/momentum.parquet')

    # Compute the optimal portfolio weights

    weights_sf = task_backtest_sf(price_filter)
    weights_sf.write_parquet('/home/stiten/Documents/sf-quant-labs/labs/mom_weights.parquet')
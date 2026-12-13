import pandas as pd


def safe_get(df, keys, required=False):
    for key in keys:
        if key in df.columns:
            return df[key].fillna(0)

    if required:
        raise KeyError(f"Nijedna od kolona nije pronađena: {keys}")

    return pd.Series(0, index=df.index)

import pandas as pd

pd.set_option("display.max_rows", 5)

try:
    reviews = pd.read_csv(
        "../input/wine-reviews/winemag-data-130k-v2.csv", index_col=0
    )
except FileNotFoundError:
    reviews = None
    print(
        "Wine reviews CSV not found at ../input/wine-reviews/winemag-data-130k-v2.csv"
    )

try:
    from learntools.core import binder  # pyright: ignore[reportMissingImports]
    from learntools.pandas.indexing_selecting_and_assigning import *  # noqa: F401,F403  # pyright: ignore[reportMissingImports]

    binder.bind(globals())
    print("Setup complete.")
except ModuleNotFoundError:
    print("Setup complete (learntools not installed).")

reviews.head()
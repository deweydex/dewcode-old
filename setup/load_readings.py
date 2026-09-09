import pandas as pd

# These invented readings let us check a table calculation by hand.
readings = pd.DataFrame({
    "site": ["Cork", "Galway", "Sligo", "Wexford"],
    "morning": [11.0, 10.5, 9.7, 12.2],
    "evening": [14.4, 14.0, 12.0, 15.1],
})

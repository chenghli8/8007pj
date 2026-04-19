# API Knowledge Base (Minimal Demo)

## pandas.DataFrame.to_sql
- Signature: DataFrame.to_sql(name, con, schema=None, if_exists='fail', index=True, index_label=None, chunksize=None, dtype=None, method=None)
- Important note: There is no built-in parameter named `upsert_key` or method named `to_sql_smart_upsert`.

## Python list
- Built-in method `.append(x)` adds one element.
- Built-in method `.extend(iterable)` appends all items from iterable.

## Python dict
- Use `.get(key, default=None)` for safe lookup.

## math
- `math.sqrt(x)` expects x >= 0 in real domain.

## numpy (core)
- Canonical import: `import numpy as np`
- `np.array(object, dtype=None, copy=True, order='K', subok=False, ndmin=0, like=None)`
- `np.mean(a, axis=None, dtype=None, out=None, keepdims=False, where=True)`
- `np.sum(a, axis=None, dtype=None, out=None, keepdims=False, initial=0, where=True)`
- Anti-hallucination note: avoid fabricated kwargs like `smart_axis` or `auto_cast`.

## pandas (common)
- `pd.read_csv(filepath_or_buffer, sep=',', header='infer', names=None, index_col=None, usecols=None, dtype=None, engine=None, ...)`
- `DataFrame.merge(right, how='inner', on=None, left_on=None, right_on=None, sort=False, suffixes=('_x','_y'), copy=None, indicator=False, validate=None)`
- `DataFrame.groupby(by=None, axis=0, level=None, as_index=True, sort=True, group_keys=True, observed=False, dropna=True)`
- Anti-hallucination note: pandas has no built-in `to_sql_smart_upsert` or `upsert_key` argument in `to_sql`.

## requests
- `requests.get(url, params=None, **kwargs)`
- `requests.post(url, data=None, json=None, **kwargs)`
- Anti-hallucination note: no generic `retry_count` positional parameter on `get/post`.

## matplotlib.pyplot
- Canonical import: `import matplotlib.pyplot as plt`
- `plt.plot(x, y, label=None, color=None, linestyle='-', marker=None, linewidth=None)`
- `plt.figure(figsize=None, dpi=None)`
- `plt.show()`
- Anti-hallucination note: avoid non-existent APIs like `plt.smart_plot`.

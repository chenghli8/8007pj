# pandas.DataFrame.merge &#8212; pandas 3.0.2 documentation

Source: https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.merge.html

pandas.DataFrame.merge — pandas 3.0.2 documentation 
 Skip to main content 

 Back to top Ctrl + K 

 Getting started 

 User Guide 

 API reference 

 Development 

 Release notes 

 Search Ctrl + K 

 Choose version 

 GitHub 

 X 

 Mastodon 

 Search Ctrl + K 

 Getting started 

 User Guide 

 API reference 

 Development 

 Release notes 

 Choose version 

 GitHub 

 X 

 Mastodon 

 Input/output 

 General functions 

 Series 

 DataFrame 
 pandas.DataFrame 

 pandas.DataFrame.index 

 pandas.DataFrame.columns 

 pandas.DataFrame.dtypes 

 pandas.DataFrame.info 

 pandas.DataFrame.select_dtypes 

 pandas.DataFrame.values 

 pandas.DataFrame.axes 

 pandas.DataFrame.ndim 

 pandas.DataFrame.size 

 pandas.DataFrame.shape 

 pandas.DataFrame.memory_usage 

 pandas.DataFrame.empty 

 pandas.DataFrame.set_flags 

 pandas.DataFrame.astype 

 pandas.DataFrame.convert_dtypes 

 pandas.DataFrame.infer_objects 

 pandas.DataFrame.copy 

 pandas.DataFrame.to_numpy 

 pandas.DataFrame.head 

 pandas.DataFrame.at 

 pandas.DataFrame.iat 

 pandas.DataFrame.loc 

 pandas.DataFrame.iloc 

 pandas.DataFrame.insert 

 pandas.DataFrame.__iter__ 

 pandas.DataFrame.items 

 pandas.DataFrame.keys 

 pandas.DataFrame.iterrows 

 pandas.DataFrame.itertuples 

 pandas.DataFrame.pop 

 pandas.DataFrame.tail 

 pandas.DataFrame.xs 

 pandas.DataFrame.get 

 pandas.DataFrame.isin 

 pandas.DataFrame.where 

 pandas.DataFrame.mask 

 pandas.DataFrame.query 

 pandas.DataFrame.isetitem 

 pandas.DataFrame.__add__ 

 pandas.DataFrame.add 

 pandas.DataFrame.sub 

 pandas.DataFrame.mul 

 pandas.DataFrame.div 

 pandas.DataFrame.truediv 

 pandas.DataFrame.floordiv 

 pandas.DataFrame.mod 

 pandas.DataFrame.pow 

 pandas.DataFrame.dot 

 pandas.DataFrame.radd 

 pandas.DataFrame.rsub 

 pandas.DataFrame.rmul 

 pandas.DataFrame.rdiv 

 pandas.DataFrame.rtruediv 

 pandas.DataFrame.rfloordiv 

 pandas.DataFrame.rmod 

 pandas.DataFrame.rpow 

 pandas.DataFrame.lt 

 pandas.DataFrame.gt 

 pandas.DataFrame.le 

 pandas.DataFrame.ge 

 pandas.DataFrame.ne 

 pandas.DataFrame.eq 

 pandas.DataFrame.combine 

 pandas.DataFrame.combine_first 

 pandas.DataFrame.apply 

 pandas.DataFrame.map 

 pandas.DataFrame.pipe 

 pandas.DataFrame.agg 

 pandas.DataFrame.aggregate 

 pandas.DataFrame.transform 

 pandas.DataFrame.groupby 

 pandas.DataFrame.rolling 

 pandas.DataFrame.expanding 

 pandas.DataFrame.ewm 

 pandas.DataFrame.abs 

 pandas.DataFrame.all 

 pandas.DataFrame.any 

 pandas.DataFrame.clip 

 pandas.DataFrame.corr 

 pandas.DataFrame.corrwith 

 pandas.DataFrame.count 

 pandas.DataFrame.cov 

 pandas.DataFrame.cummax 

 pandas.DataFrame.cummin 

 pandas.DataFrame.cumprod 

 pandas.DataFrame.cumsum 

 pandas.DataFrame.describe 

 pandas.DataFrame.diff 

 pandas.DataFrame.eval 

 pandas.DataFrame.kurt 

 pandas.DataFrame.kurtosis 

 pandas.DataFrame.max 

 pandas.DataFrame.mean 

 pandas.DataFrame.median 

 pandas.DataFrame.min 

 pandas.DataFrame.mode 

 pandas.DataFrame.pct_change 

 pandas.DataFrame.prod 

 pandas.DataFrame.product 

 pandas.DataFrame.quantile 

 pandas.DataFrame.rank 

 pandas.DataFrame.round 

 pandas.DataFrame.sem 

 pandas.DataFrame.skew 

 pandas.DataFrame.sum 

 pandas.DataFrame.std 

 pandas.DataFrame.var 

 pandas.DataFrame.nunique 

 pandas.DataFrame.value_counts 

 pandas.DataFrame.add_prefix 

 pandas.DataFrame.add_suffix 

 pandas.DataFrame.align 

 pandas.DataFrame.at_time 

 pandas.DataFrame.between_time 

 pandas.DataFrame.drop 

 pandas.DataFrame.drop_duplicates 

 pandas.DataFrame.duplicated 

 pandas.DataFrame.equals 

 pandas.DataFrame.filter 

 pandas.DataFrame.idxmax 

 pandas.DataFrame.idxmin 

 pandas.DataFrame.reindex 

 pandas.DataFrame.reindex_like 

 pandas.DataFrame.rename 

 pandas.DataFrame.rename_axis 

 pandas.DataFrame.reset_index 

 pandas.DataFrame.sample 

 pandas.DataFrame.set_axis 

 pandas.DataFrame.set_index 

 pandas.DataFrame.take 

 pandas.DataFrame.truncate 

 pandas.DataFrame.bfill 

 pandas.DataFrame.dropna 

 pandas.DataFrame.ffill 

 pandas.DataFrame.fillna 

 pandas.DataFrame.interpolate 

 pandas.DataFrame.isna 

 pandas.DataFrame.isnull 

 pandas.DataFrame.notna 

 pandas.DataFrame.notnull 

 pandas.DataFrame.replace 

 pandas.DataFrame.droplevel 

 pandas.DataFrame.pivot 

 pandas.DataFrame.pivot_table 

 pandas.DataFrame.reorder_levels 

 pandas.DataFrame.sort_values 

 pandas.DataFrame.sort_index 

 pandas.DataFrame.nlargest 

 pandas.DataFrame.nsmallest 

 pandas.DataFrame.swaplevel 

 pandas.DataFrame.stack 

 pandas.DataFrame.unstack 

 pandas.DataFrame.melt 

 pandas.DataFrame.explode 

 pandas.DataFrame.squeeze 

 pandas.DataFrame.to_xarray 

 pandas.DataFrame.T 

 pandas.DataFrame.transpose 

 pandas.DataFrame.assign 

 pandas.DataFrame.compare 

 pandas.DataFrame.join 

 pandas.DataFrame.merge 

 pandas.DataFrame.update 

 pandas.DataFrame.asfreq 

 pandas.DataFrame.asof 

 pandas.DataFrame.shift 

 pandas.DataFrame.first_valid_index 

 pandas.DataFrame.last_valid_index 

 pandas.DataFrame.resample 

 pandas.DataFrame.to_period 

 pandas.DataFrame.to_timestamp 

 pandas.DataFrame.tz_convert 

 pandas.DataFrame.tz_localize 

 pandas.Flags 

 pandas.DataFrame.attrs 

 pandas.DataFrame.plot 

 pandas.DataFrame.plot.area 

 pandas.DataFrame.plot.bar 

 pandas.DataFrame.plot.barh 

 pandas.DataFrame.plot.box 

 pandas.DataFrame.plot.density 

 pandas.DataFrame.plot.hexbin 

 pandas.DataFrame.plot.hist 

 pandas.DataFrame.plot.kde 

 pandas.DataFrame.plot.line 

 pandas.DataFrame.plot.pie 

 pandas.DataFrame.plot.scatter 

 pandas.DataFrame.boxplot 

 pandas.DataFrame.hist 

 pandas.DataFrame.sparse.density 

 pandas.DataFrame.sparse.from_spmatrix 

 pandas.DataFrame.sparse.to_coo 

 pandas.DataFrame.sparse.to_dense 

 pandas.DataFrame.from_arrow 

 pandas.DataFrame.from_dict 

 pandas.DataFrame.from_records 

 pandas.DataFrame.to_orc 

 pandas.DataFrame.to_parquet 

 pandas.DataFrame.to_pickle 

 pandas.DataFrame.to_csv 

 pandas.DataFrame.to_hdf 

 pandas.DataFrame.to_sql 

 pandas.DataFrame.to_dict 

 pandas.DataFrame.to_excel 

 pandas.DataFrame.to_json 

 pandas.DataFrame.to_html 

 pandas.DataFrame.to_feather 

 pandas.DataFrame.to_latex 

 pandas.DataFrame.to_stata 

 pandas.DataFrame.to_records 

 pandas.DataFrame.to_string 

 pandas.DataFrame.to_clipboard 

 pandas.DataFrame.to_markdown 

 pandas.DataFrame.style 

 pandas.DataFrame.__dataframe__ 

 pandas arrays, scalars, and data types 

 Index objects 

 Date offsets 

 Window 

 GroupBy 

 Resampling 

 Style 

 Plotting 

 Options and settings 

 Extensions 

 Testing 

 Missing values 

 pandas typing aliases 

 API reference 

 DataFrame 

 pandas.DataFrame.merge 

 pandas.DataFrame.merge # 
 DataFrame. merge ( right , how = 'inner' , on = None , left_on = None , right_on = None , left_index = False , right_index = False , sort = False , suffixes = ('_x' , '_y') , copy = <no_default> , indicator = False , validate = None ) [source] # 
 Merge DataFrame or named Series objects with a database-style join. 

 A named Series object is treated as a DataFrame with a single named column. 

 The join is done on columns or indexes. If joining columns on
columns, the DataFrame indexes will be ignored . Otherwise if joining indexes
on indexes or indexes on a column or columns, the index will be passed on.
When performing a cross merge, no column specifications to merge on are
allowed. 

 Warning 

 If both key columns contain rows where the key is a null value, those
rows will be matched against each other. This is different from usual SQL
join behaviour and can lead to unexpected results. 

 Parameters : right DataFrame or named Series 
 Object to merge with. 
 how {‘left’, ‘right’, ‘outer’, ‘inner’, ‘cross’, ‘left_anti’, ‘right_anti’}, 
 default ‘inner’
Type of merge to be performed. 

 left: use only keys from left frame, similar to a SQL left outer join;
preserve key order. 

 right: use only keys from right frame, similar to a SQL right outer join;
preserve key order. 

 outer: use union of keys from both frames, similar to a SQL full outer
join; sort keys lexicographically. 

 inner: use intersection of keys from both frames, similar to a SQL inner
join; preserve the order of the left keys. 

 cross: creates the cartesian product from both frames, preserves the order
of the left keys. 

 left_anti: use only keys from left frame that are not in right frame, similar
to SQL left anti join; preserve key order. 

 Added in version 3.0. 

 right_anti: use only keys from right frame that are not in left frame, similar
to SQL right anti join; preserve key order. 

 Added in version 3.0. 

 on Hashable or a sequence of the previous 
 Column or index level names to join on. These must be found in both
DataFrames. If on is None and not merging on indexes then this defaults
to the intersection of the columns in both DataFrames. 
 left_on Hashable or a sequence of the previous, or array-like 
 Column or index level names to join on in the left DataFrame. Can also
be an array or list of arrays of the length of the left DataFrame.
These arrays are treated as if they are columns. 
 right_on Hashable or a sequence of the previous, or array-like 
 Column or index level names to join on in the right DataFrame. Can also
be an array or list of arrays of the length of the right DataFrame.
These arrays are treated as if they are columns. 
 left_index bool, default False 
 Use the index from the left DataFrame as the join key(s). If it is a
MultiIndex, the number of keys in the other DataFrame (either the index
or a number of columns) must match the number of levels. 
 right_index bool, default False 
 Use the index from the right DataFrame as the join key. Same caveats as
left_index. 
 sort bool, default False 
 Sort the join keys lexicographically in the result DataFrame. If False,
the order of the join keys depends on the join type (how keyword). 
 suffixes list-like, default is (“_x”, “_y”) 
 A length-2 sequence where each element is optionally a string
indicating the suffix to add to overlapping column names in left and right respectively. Pass a value of None instead
of a string to indicate that the column name from left or right should be left as-is, with no suffix. At least one of the
values must not be None. 
 copy bool, default False 
 This keyword is now ignored; changing its value will have no
impact on the method. 

 Deprecated since version 3.0.0: This keyword is ignored and will be removed in pandas 4.0. Since
pandas 3.0, this method always returns a new object using a lazy
copy mechanism that defers copies until necessary
(Copy-on-Write). See the user guide on Copy-on-Write for more details. 

 indicator bool or str, default False 
 If True, adds a column to the output DataFrame called “_merge” with
information on the source of each row. The column can be given a different
name by providing a string argument. The column will have a Categorical
type with the value of “left_only” for observations whose merge key only
appears in the left DataFrame, “right_only” for observations
whose merge key only appears in the right DataFrame, and “both”
if the observation’s merge key is found in both DataFrames. 
 validate str, optional 
 If specified, checks if merge is of specified type. 

 “one_to_one” or “1:1”: check if merge keys are unique in both
left and right datasets. 

 “one_to_many” or “1:m”: check if merge keys are unique in left
dataset. 

 “many_to_one” or “m:1”: check if merge keys are unique in right
dataset. 

 “many_to_many” or “m:m”: allowed, but does not result in checks. 

 Returns : DataFrame 
 A DataFrame of the two merged objects. 

 See also 
 merge_ordered 
 Merge with optional filling/interpolation. 
 merge_asof 
 Merge on nearest keys. 
 DataFrame.join 
 Similar method using indices. 

 Examples 

 >>> df1 = pd . DataFrame ({ 'lkey' : [ 'foo' , 'bar' , 'baz' , 'foo' ], ... 'value' : [ 1 , 2 , 3 , 5 ]}) >>> df2 = pd . DataFrame ({ 'rkey' : [ 'foo' , 'bar' , 'baz' , 'foo' ], ... 'value' : [ 5 , 6 , 7 , 8 ]}) >>> df1 lkey value 0 foo 1 1 bar 2 2 baz 3 3 foo 5 >>> df2 rkey value 0 foo 5 1 bar 6 2 baz 7 3 foo 8 

 Merge df1 and df2 on the lkey and rkey columns. The value columns have
the default suffixes, _x and _y, appended. 

 >>> df1 . merge ( df2 , left_on = 'lkey' , right_on = 'rkey' ) lkey value_x rkey value_y 0 foo 1 foo 5 1 foo 1 foo 8 2 bar 2 bar 6 3 baz 3 baz 7 4 foo 5 foo 5 5 foo 5 foo 8 

 Merge DataFrames df1 and df2 with specified left and right suffixes
appended to any overlapping columns. 

 >>> df1 . merge ( df2 , left_on = 'lkey' , right_on = 'rkey' , ... suffixes = ( '_left' , '_right' )) lkey value_left rkey value_right 0 foo 1 foo 5 1 foo 1 foo 8 2 bar 2 bar 6 3 baz 3 baz 7 4 foo 5 foo 5 5 foo 5 foo 8 

 Merge DataFrames df1 and df2, but raise an exception if the DataFrames have
any overlapping columns. 

 >>> df1 . merge ( df2 , left_on = 'lkey' , right_on = 'rkey' , suffixes = ( False , False )) Traceback (most recent call last): ... ValueError : columns overlap but no suffix specified: Index(['value'], dtype='object') 

 >>> df1 = pd . DataFrame ({ 'a' : [ 'foo' , 'bar' ], 'b' : [ 1 , 2 ]}) >>> df2 = pd . DataFrame ({ 'a' : [ 'foo' , 'baz' ], 'c' : [ 3 , 4 ]}) >>> df1 a b 0 foo 1 1 bar 2 >>> df2 a c 0 foo 3 1 baz 4 

 >>> df1 . merge ( df2 , how = 'inner' , on = 'a' ) a b c 0 foo 1 3 

 >>> df1 . merge ( df2 , how = 'left' , on = 'a' ) a b c 0 foo 1 3.0 1 bar 2 NaN 

 >>> df1 = pd . DataFrame ({ 'left' : [ 'foo' , 'bar' ]}) >>> df2 = pd . DataFrame ({ 'right' : [ 7 , 8 ]}) >>> df1 left 0 foo 1 bar >>> df2 right 0 7 1 8 

 >>> df1 . merge ( df2 , how = 'cross' ) left right 0 foo 7 1 foo 8 2 bar 7 3 bar 8 

 previous 

 pandas.DataFrame.join 

 next 

 pandas.DataFrame.update 

 On this page 

 DataFrame.merge() 

 © 2026, pandas via NumFOCUS, Inc. Hosted by OVHcloud . 

 Created using Sphinx 9.0.4. 

 Built with the PyData Sphinx Theme 0.16.1.

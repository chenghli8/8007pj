# pandas.DataFrame.groupby &#8212; pandas 3.0.2 documentation

Source: https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.groupby.html

pandas.DataFrame.groupby — pandas 3.0.2 documentation 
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

 pandas.DataFrame.groupby 

 pandas.DataFrame.groupby # 
 DataFrame. groupby ( by = None , level = None , * , as_index = True , sort = True , group_keys = True , observed = True , dropna = True ) [source] # 
 Group DataFrame using a mapper or by a Series of columns. 

 A groupby operation involves some combination of splitting the
object, applying a function, and combining the results. This can be
used to group large amounts of data and compute operations on these
groups. 
 Parameters : by mapping, function, label, pd.Grouper or list of such 
 Used to determine the groups for the groupby.
If by is a function, it’s called on each value of the object’s
index. If a dict or Series is passed, the Series or dict VALUES
will be used to determine the groups (the Series’ values are first
aligned; see .align() method). If a list or ndarray of length
equal to the number of rows is passed (see the groupby user guide ),
the values are used as-is to determine the groups. A label or list
of labels may be passed to group by the columns in self .
Notice that a tuple is interpreted as a (single) key. 
 level int, level name, or sequence of such, default None 
 If the axis is a MultiIndex (hierarchical), group by a particular
level or levels. Do not specify both by and level . 
 as_index bool, default True 
 Return object with group labels as the
index. Only relevant for DataFrame input. as_index=False is
effectively “SQL-style” grouped output. This argument has no effect
on filtrations (see the filtrations in the user guide ),
such as head() , tail() , nth() and in transformations
(see the transformations in the user guide ). 
 sort bool, default True 
 Sort group keys. Get better performance by turning this off.
Note this does not influence the order of observations within each
group. Groupby preserves the order of rows within each group. If False,
the groups will appear in the same order as they did in the original
DataFrame.
This argument has no effect on filtrations (see the filtrations
in the user guide ),
such as head() , tail() , nth() and in transformations
(see the transformations in the user guide ). 

 Changed in version 2.0.0: Specifying sort=False with an ordered categorical grouper will no
longer sort the values. 

 group_keys bool, default True 
 When calling apply and the by argument produces a like-indexed
(i.e. a transform ) result, add group keys to
index to identify pieces. By default group keys are not included
when the result’s index (and column) labels match the inputs, and
are included otherwise. 

 Changed in version 2.0.0: group_keys now defaults to True . 

 observed bool, default True 
 This only applies if any of the groupers are Categoricals.
If True: only show observed values for categorical groupers.
If False: show all values for categorical groupers. 

 Changed in version 3.0.0: The default value is now True . 

 dropna bool, default True 
 If True, and if group keys contain NA values, NA values together
with row/column will be dropped.
If False, NA values will also be treated as the key in groups. 
 Returns : pandas.api.typing.DataFrameGroupBy 
 Returns a groupby object that contains information about the groups. 

 See also 
 resample 
 Convenience method for frequency conversion and resampling of time series. 

 Notes 

 See the user guide for more
detailed usage and examples, including splitting an object into groups,
iterating through groups, selecting a group, aggregation, and more. 

 The implementation of groupby is hash-based, meaning in particular that
objects that compare as equal will be considered to be in the same group.
An exception to this is that pandas has special handling of NA values:
any NA values will be collapsed to a single group, regardless of how
they compare. See the user guide linked above for more details. 

 Examples 

 >>> df = pd . DataFrame ( ... { ... "Animal" : [ "Falcon" , "Falcon" , "Parrot" , "Parrot" ], ... "Max Speed" : [ 380.0 , 370.0 , 24.0 , 26.0 ], ... } ... ) >>> df Animal Max Speed 0 Falcon 380.0 1 Falcon 370.0 2 Parrot 24.0 3 Parrot 26.0 >>> df . groupby ([ "Animal" ]) . mean () Max Speed Animal Falcon 375.0 Parrot 25.0 

 Hierarchical Indexes 

 We can groupby different levels of a hierarchical index
using the level parameter: 

 >>> arrays = [ ... [ "Falcon" , "Falcon" , "Parrot" , "Parrot" ], ... [ "Captive" , "Wild" , "Captive" , "Wild" ], ... ] >>> index = pd . MultiIndex . from_arrays ( arrays , names = ( "Animal" , "Type" )) >>> df = pd . DataFrame ({ "Max Speed" : [ 390.0 , 350.0 , 30.0 , 20.0 ]}, index = index ) >>> df Max Speed Animal Type Falcon Captive 390.0 Wild 350.0 Parrot Captive 30.0 Wild 20.0 >>> df . groupby ( level = 0 ) . mean () Max Speed Animal Falcon 370.0 Parrot 25.0 >>> df . groupby ( level = "Type" ) . mean () Max Speed Type Captive 210.0 Wild 185.0 

 We can also choose to include NA in group keys or not by setting dropna parameter, the default setting is True . 

 >>> arr = [[ 1 , 2 , 3 ], [ 1 , None , 4 ], [ 2 , 1 , 3 ], [ 1 , 2 , 2 ]] >>> df = pd . DataFrame ( arr , columns = [ "a" , "b" , "c" ]) 

 >>> df . groupby ( by = [ "b" ]) . sum () a c b 1.0 2 3 2.0 2 5 

 >>> df . groupby ( by = [ "b" ], dropna = False ) . sum () a c b 1.0 2 3 2.0 2 5 NaN 1 4 

 >>> arr = [[ "a" , 12 , 12 ], [ None , 12.3 , 33.0 ], [ "b" , 12.3 , 123 ], [ "a" , 1 , 1 ]] >>> df = pd . DataFrame ( arr , columns = [ "a" , "b" , "c" ]) 

 >>> df . groupby ( by = "a" ) . sum () b c a a 13.0 13.0 b 12.3 123.0 

 >>> df . groupby ( by = "a" , dropna = False ) . sum () b c a a 13.0 13.0 b 12.3 123.0 NaN 12.3 33.0 

 When using .apply() , use group_keys to include or exclude the
group keys. The group_keys argument defaults to True (include). 

 >>> df = pd . DataFrame ( ... { ... "Animal" : [ "Falcon" , "Falcon" , "Parrot" , "Parrot" ], ... "Max Speed" : [ 380.0 , 370.0 , 24.0 , 26.0 ], ... } ... ) >>> df . groupby ( "Animal" , group_keys = True )[[ "Max Speed" ]] . apply ( lambda x : x ) Max Speed Animal Falcon 0 380.0 1 370.0 Parrot 2 24.0 3 26.0 

 >>> df . groupby ( "Animal" , group_keys = False )[[ "Max Speed" ]] . apply ( lambda x : x ) Max Speed 0 380.0 1 370.0 2 24.0 3 26.0 

 previous 

 pandas.DataFrame.transform 

 next 

 pandas.DataFrame.rolling 

 On this page 

 DataFrame.groupby() 

 © 2026, pandas via NumFOCUS, Inc. Hosted by OVHcloud . 

 Created using Sphinx 9.0.4. 

 Built with the PyData Sphinx Theme 0.16.1.

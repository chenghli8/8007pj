# numpy.reshape &#8212; NumPy v2.4 Manual

Source: https://numpy.org/doc/stable/reference/generated/numpy.reshape.html

numpy.reshape — NumPy v2.4 Manual 
 Skip to main content 

 Back to top Ctrl + K 

 User Guide 

 API reference 

 Building from source 

 Development 

 Release notes 

 Learn 

 More 
 NEPs 

 Choose version 

 GitHub 

 User Guide 

 API reference 

 Building from source 

 Development 

 Release notes 

 Learn 

 NEPs 

 Choose version 

 GitHub 

 Section Navigation 

 NumPy’s module structure 

 Array objects 

 Universal functions ( ufunc ) 

 Routines and objects by topic 
 Constants 

 Array creation routines 

 Array manipulation routines 
 numpy.copyto 

 numpy.ndim 

 numpy.shape 

 numpy.size 

 numpy.reshape 

 numpy.ravel 

 numpy.ndarray.flat 

 numpy.ndarray.flatten 

 numpy.moveaxis 

 numpy.rollaxis 

 numpy.swapaxes 

 numpy.ndarray.T 

 numpy.transpose 

 numpy.permute_dims 

 numpy.matrix_transpose 

 numpy.atleast_1d 

 numpy.atleast_2d 

 numpy.atleast_3d 

 numpy.broadcast 

 numpy.broadcast_to 

 numpy.broadcast_arrays 

 numpy.expand_dims 

 numpy.squeeze 

 numpy.asarray 

 numpy.asanyarray 

 numpy.asmatrix 

 numpy.asfortranarray 

 numpy.ascontiguousarray 

 numpy.asarray_chkfinite 

 numpy.require 

 numpy.concatenate 

 numpy.concat 

 numpy.stack 

 numpy.block 

 numpy.vstack 

 numpy.hstack 

 numpy.dstack 

 numpy.column_stack 

 numpy.split 

 numpy.array_split 

 numpy.dsplit 

 numpy.hsplit 

 numpy.vsplit 

 numpy.unstack 

 numpy.tile 

 numpy.repeat 

 numpy.delete 

 numpy.insert 

 numpy.append 

 numpy.resize 

 numpy.trim_zeros 

 numpy.unique 

 numpy.pad 

 numpy.flip 

 numpy.fliplr 

 numpy.flipud 

 numpy.roll 

 numpy.rot90 

 Bit-wise operations 

 String functionality 

 Datetime support functions 

 Data type routines 

 Mathematical functions with automatic domain 

 Floating point error handling 

 Exceptions and Warnings 

 Discrete Fourier Transform 

 Functional programming 

 Input and output 

 Indexing routines 

 Linear algebra 

 Logic functions 

 Masked array operations 

 Mathematical functions 

 Miscellaneous routines 

 Polynomials 

 Random sampling 

 Set routines 

 Sorting, searching, and counting 

 Statistics 

 Test support 

 Window functions 

 Typing ( numpy.typing ) 

 Packaging 

 NumPy C-API 

 Array API standard compatibility 

 CPU/SIMD optimizations 

 Thread Safety 

 Global Configuration Options 

 NumPy security 

 Testing guidelines 

 Status of numpy.distutils and migration advice 

 numpy.distutils user guide 

 NumPy and SWIG 

 NumPy reference 

 Routines and objects by topic 

 Array manipulation routines 

 numpy.reshape 

 numpy.reshape # 
 numpy. reshape ( a , / , shape , order = 'C' , * , copy = None ) [source] # 
 Gives a new shape to an array without changing its data. 
 Parameters : a array_like 
 Array to be reshaped. 
 shape int or tuple of ints 
 The new shape should be compatible with the original shape. If
an integer, then the result will be a 1-D array of that length.
One shape dimension can be -1. In this case, the value is
inferred from the length of the array and remaining dimensions. 
 order {‘C’, ‘F’, ‘A’}, optional 
 Read the elements of a using this index order, and place the
elements into the reshaped array using this index order. ‘C’
means to read / write the elements using C-like index order,
with the last axis index changing fastest, back to the first
axis index changing slowest. ‘F’ means to read / write the
elements using Fortran-like index order, with the first index
changing fastest, and the last index changing slowest. Note that
the ‘C’ and ‘F’ options take no account of the memory layout of
the underlying array, and only refer to the order of indexing.
‘A’ means to read / write the elements in Fortran-like index
order if a is Fortran contiguous in memory, C-like order
otherwise. 
 copy bool, optional 
 If True , then the array data is copied. If None , a copy will
only be made if it’s required by order . For False it raises
a ValueError if a copy cannot be avoided. Default: None . 
 Returns : reshaped_array ndarray 
 This will be a new view object if possible; otherwise, it will
be a copy. Note there is no guarantee of the memory layout (C- or
Fortran- contiguous) of the returned array. 

 See also 
 ndarray.reshape 
 Equivalent method. 

 Notes 

 It is not always possible to change the shape of an array without copying
the data. 

 The order keyword gives the index ordering both for fetching the values from a , and then placing the values into the output
array. For example, let’s say you have an array: 

 >>> a = np . arange ( 6 ) . reshape (( 3 , 2 )) >>> a array([[0, 1], [2, 3], [4, 5]]) 

 You can think of reshaping as first raveling the array (using the given
index order), then inserting the elements from the raveled array into the
new array using the same kind of index ordering as was used for the
raveling. 

 >>> np . reshape ( a , ( 2 , 3 )) # C-like index ordering array([[0, 1, 2], [3, 4, 5]]) >>> np . reshape ( np . ravel ( a ), ( 2 , 3 )) # equivalent to C ravel then C reshape array([[0, 1, 2], [3, 4, 5]]) >>> np . reshape ( a , ( 2 , 3 ), order = 'F' ) # Fortran-like index ordering array([[0, 4, 3], [2, 1, 5]]) >>> np . reshape ( np . ravel ( a , order = 'F' ), ( 2 , 3 ), order = 'F' ) array([[0, 4, 3], [2, 1, 5]]) 

 Examples 

 Try it in your browser! 

 >>> import numpy as np >>> a = np . array ([[ 1 , 2 , 3 ], [ 4 , 5 , 6 ]]) >>> np . reshape ( a , 6 ) array([1, 2, 3, 4, 5, 6]) >>> np . reshape ( a , 6 , order = 'F' ) array([1, 4, 2, 5, 3, 6]) 

 >>> np . reshape ( a , ( 3 , - 1 )) # the unspecified value is inferred to be 2 array([[1, 2], [3, 4], [5, 6]]) 

 Go Back Open In Tab 

 previous 

 numpy.size 

 next 

 numpy.ravel 

 On this page 

 reshape 

 © Copyright 2008-2025, NumPy Developers. 

 Created using Sphinx 7.2.6. 

 Built with the PyData Sphinx Theme 0.16.1.

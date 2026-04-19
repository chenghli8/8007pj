# numpy.sum &#8212; NumPy v2.4 Manual

Source: https://numpy.org/doc/stable/reference/generated/numpy.sum.html

numpy.sum — NumPy v2.4 Manual 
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
 numpy.sin 

 numpy.cos 

 numpy.tan 

 numpy.arcsin 

 numpy.asin 

 numpy.arccos 

 numpy.acos 

 numpy.arctan 

 numpy.atan 

 numpy.hypot 

 numpy.arctan2 

 numpy.atan2 

 numpy.degrees 

 numpy.radians 

 numpy.unwrap 

 numpy.deg2rad 

 numpy.rad2deg 

 numpy.sinh 

 numpy.cosh 

 numpy.tanh 

 numpy.arcsinh 

 numpy.asinh 

 numpy.arccosh 

 numpy.acosh 

 numpy.arctanh 

 numpy.atanh 

 numpy.round 

 numpy.around 

 numpy.rint 

 numpy.fix 

 numpy.floor 

 numpy.ceil 

 numpy.trunc 

 numpy.prod 

 numpy.sum 

 numpy.nanprod 

 numpy.nansum 

 numpy.cumulative_sum 

 numpy.cumulative_prod 

 numpy.cumprod 

 numpy.cumsum 

 numpy.nancumprod 

 numpy.nancumsum 

 numpy.diff 

 numpy.ediff1d 

 numpy.gradient 

 numpy.cross 

 numpy.trapezoid 

 numpy.exp 

 numpy.expm1 

 numpy.exp2 

 numpy.log 

 numpy.log10 

 numpy.log2 

 numpy.log1p 

 numpy.logaddexp 

 numpy.logaddexp2 

 numpy.i0 

 numpy.sinc 

 numpy.signbit 

 numpy.copysign 

 numpy.frexp 

 numpy.ldexp 

 numpy.nextafter 

 numpy.spacing 

 numpy.lcm 

 numpy.gcd 

 numpy.add 

 numpy.reciprocal 

 numpy.positive 

 numpy.negative 

 numpy.multiply 

 numpy.divide 

 numpy.power 

 numpy.pow 

 numpy.subtract 

 numpy.true_divide 

 numpy.floor_divide 

 numpy.float_power 

 numpy.fmod 

 numpy.mod 

 numpy.modf 

 numpy.remainder 

 numpy.divmod 

 numpy.angle 

 numpy.real 

 numpy.imag 

 numpy.conj 

 numpy.conjugate 

 numpy.maximum 

 numpy.max 

 numpy.amax 

 numpy.fmax 

 numpy.nanmax 

 numpy.minimum 

 numpy.min 

 numpy.amin 

 numpy.fmin 

 numpy.nanmin 

 numpy.convolve 

 numpy.clip 

 numpy.sqrt 

 numpy.cbrt 

 numpy.square 

 numpy.absolute 

 numpy.fabs 

 numpy.sign 

 numpy.heaviside 

 numpy.nan_to_num 

 numpy.real_if_close 

 numpy.interp 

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

 Mathematical functions 

 numpy.sum 

 numpy.sum # 
 numpy. sum ( a , axis=None , dtype=None , out=None , keepdims=<no value> , initial=<no value> , where=<no value> ) [source] # 
 Sum of array elements over a given axis. 
 Parameters : a array_like 
 Elements to sum. 
 axis None or int or tuple of ints, optional 
 Axis or axes along which a sum is performed. The default,
axis=None, will sum all of the elements of the input array. If
axis is negative it counts from the last to the first axis. If
axis is a tuple of ints, a sum is performed on all of the axes
specified in the tuple instead of a single axis or all the axes as
before. 
 dtype dtype, optional 
 The type of the returned array and of the accumulator in which the
elements are summed. The dtype of a is used by default unless a has an integer dtype of less precision than the default platform
integer. In that case, if a is signed then the platform integer
is used while if a is unsigned then an unsigned integer of the
same precision as the platform integer is used. 
 out ndarray, optional 
 Alternative output array in which to place the result. It must have
the same shape as the expected output, but the type of the output
values will be cast if necessary. 
 keepdims bool, optional 
 If this is set to True, the axes which are reduced are left
in the result as dimensions with size one. With this option,
the result will broadcast correctly against the input array. 

 If the default value is passed, then keepdims will not be
passed through to the sum method of sub-classes of ndarray , however any non-default value will be. If the
sub-class’ method does not implement keepdims any
exceptions will be raised. 
 initial scalar, optional 
 Starting value for the sum. See reduce for details. 
 where array_like of bool, optional 
 Elements to include in the sum. See reduce for details. 
 Returns : sum_along_axis ndarray 
 An array with the same shape as a , with the specified
axis removed. If a is a 0-d array, or if axis is None, a scalar
is returned. If an output array is specified, a reference to out is returned. 

 See also 
 ndarray.sum 
 Equivalent method. 
 add 
 numpy.add.reduce equivalent function. 
 cumsum 
 Cumulative sum of array elements. 
 trapezoid 
 Integration of array values using composite trapezoidal rule. 
 mean , average 

 Notes 

 Arithmetic is modular when using integer types, and no error is
raised on overflow. 

 The sum of an empty array is the neutral element 0: 

 >>> np . sum ([]) 0.0 

 For floating point numbers the numerical precision of sum (and np.add.reduce ) is in general limited by directly adding each number
individually to the result causing rounding errors in every step.
However, often numpy will use a numerically better approach (partial
pairwise summation) leading to improved precision in many use-cases.
This improved precision is always provided when no axis is given.
When axis is given, it will depend on which axis is summed.
Technically, to provide the best speed possible, the improved precision
is only used when the summation is along the fast axis in memory.
Note that the exact precision may vary depending on other parameters.
In contrast to NumPy, Python’s math.fsum function uses a slower but
more precise approach to summation.
Especially when summing a large number of lower precision floating point
numbers, such as float32 , numerical errors can become significant.
In such cases it can be advisable to use dtype=”float64” to use a higher
precision for the output. 

 Examples 

 Try it in your browser! 

 >>> import numpy as np >>> np . sum ([ 0.5 , 1.5 ]) 2.0 >>> np . sum ([ 0.5 , 0.7 , 0.2 , 1.5 ], dtype = np . int32 ) np.int32(1) >>> np . sum ([[ 0 , 1 ], [ 0 , 5 ]]) 6 >>> np . sum ([[ 0 , 1 ], [ 0 , 5 ]], axis = 0 ) array([0, 6]) >>> np . sum ([[ 0 , 1 ], [ 0 , 5 ]], axis = 1 ) array([1, 5]) >>> np . sum ([[ 0 , 1 ], [ np . nan , 5 ]], where = [ False , True ], axis = 1 ) array([1., 5.]) 

 If the accumulator is too small, overflow occurs: 

 >>> np . ones ( 128 , dtype = np . int8 ) . sum ( dtype = np . int8 ) np.int8(-128) 

 You can also start the sum with a value other than zero: 

 >>> np . sum ([ 10 ], initial = 5 ) 15 

 Go Back Open In Tab 

 previous 

 numpy.prod 

 next 

 numpy.nanprod 

 On this page 

 sum 

 © Copyright 2008-2025, NumPy Developers. 

 Created using Sphinx 7.2.6. 

 Built with the PyData Sphinx Theme 0.16.1.

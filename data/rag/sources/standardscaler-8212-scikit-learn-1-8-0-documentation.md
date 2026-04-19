# StandardScaler &#8212; scikit-learn 1.8.0 documentation

Source: https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.StandardScaler.html

StandardScaler — scikit-learn 1.8.0 documentation 
 Skip to main content 

 Back to top Ctrl + K 

 Install 

 User Guide 

 API 

 Examples 

 Community 

 More 
 Getting Started 

 Release History 

 Glossary 

 Development 

 FAQ 

 Support 

 Related Projects 

 Roadmap 

 Governance 

 About us 

 GitHub 

 Choose version 

 Install 

 User Guide 

 API 

 Examples 

 Community 

 Getting Started 

 Release History 

 Glossary 

 Development 

 FAQ 

 Support 

 Related Projects 

 Roadmap 

 Governance 

 About us 

 GitHub 

 Choose version 

 Section Navigation 

 sklearn 
 config_context 

 get_config 

 set_config 

 show_versions 

 sklearn.base 
 BaseEstimator 

 BiclusterMixin 

 ClassNamePrefixFeaturesOutMixin 

 ClassifierMixin 

 ClusterMixin 

 DensityMixin 

 MetaEstimatorMixin 

 OneToOneFeatureMixin 

 OutlierMixin 

 RegressorMixin 

 TransformerMixin 

 clone 

 is_classifier 

 is_clusterer 

 is_regressor 

 is_outlier_detector 

 sklearn.calibration 
 CalibratedClassifierCV 

 calibration_curve 

 CalibrationDisplay 

 sklearn.cluster 
 AffinityPropagation 

 AgglomerativeClustering 

 Birch 

 BisectingKMeans 

 DBSCAN 

 FeatureAgglomeration 

 HDBSCAN 

 KMeans 

 MeanShift 

 MiniBatchKMeans 

 OPTICS 

 SpectralBiclustering 

 SpectralClustering 

 SpectralCoclustering 

 affinity_propagation 

 cluster_optics_dbscan 

 cluster_optics_xi 

 compute_optics_graph 

 dbscan 

 estimate_bandwidth 

 k_means 

 kmeans_plusplus 

 mean_shift 

 spectral_clustering 

 ward_tree 

 sklearn.compose 
 ColumnTransformer 

 TransformedTargetRegressor 

 make_column_selector 

 make_column_transformer 

 sklearn.covariance 
 EllipticEnvelope 

 EmpiricalCovariance 

 GraphicalLasso 

 GraphicalLassoCV 

 LedoitWolf 

 MinCovDet 

 OAS 

 ShrunkCovariance 

 empirical_covariance 

 graphical_lasso 

 ledoit_wolf 

 ledoit_wolf_shrinkage 

 oas 

 shrunk_covariance 

 sklearn.cross_decomposition 
 CCA 

 PLSCanonical 

 PLSRegression 

 PLSSVD 

 sklearn.datasets 
 clear_data_home 

 dump_svmlight_file 

 fetch_20newsgroups 

 fetch_20newsgroups_vectorized 

 fetch_california_housing 

 fetch_covtype 

 fetch_file 

 fetch_kddcup99 

 fetch_lfw_pairs 

 fetch_lfw_people 

 fetch_olivetti_faces 

 fetch_openml 

 fetch_rcv1 

 fetch_species_distributions 

 get_data_home 

 load_breast_cancer 

 load_diabetes 

 load_digits 

 load_files 

 load_iris 

 load_linnerud 

 load_sample_image 

 load_sample_images 

 load_svmlight_file 

 load_svmlight_files 

 load_wine 

 make_biclusters 

 make_blobs 

 make_checkerboard 

 make_circles 

 make_classification 

 make_friedman1 

 make_friedman2 

 make_friedman3 

 make_gaussian_quantiles 

 make_hastie_10_2 

 make_low_rank_matrix 

 make_moons 

 make_multilabel_classification 

 make_regression 

 make_s_curve 

 make_sparse_coded_signal 

 make_sparse_spd_matrix 

 make_sparse_uncorrelated 

 make_spd_matrix 

 make_swiss_roll 

 sklearn.decomposition 
 DictionaryLearning 

 FactorAnalysis 

 FastICA 

 IncrementalPCA 

 KernelPCA 

 LatentDirichletAllocation 

 MiniBatchDictionaryLearning 

 MiniBatchNMF 

 MiniBatchSparsePCA 

 NMF 

 PCA 

 SparseCoder 

 SparsePCA 

 TruncatedSVD 

 dict_learning 

 dict_learning_online 

 fastica 

 non_negative_factorization 

 sparse_encode 

 sklearn.discriminant_analysis 
 LinearDiscriminantAnalysis 

 QuadraticDiscriminantAnalysis 

 sklearn.dummy 
 DummyClassifier 

 DummyRegressor 

 sklearn.ensemble 
 AdaBoostClassifier 

 AdaBoostRegressor 

 BaggingClassifier 

 BaggingRegressor 

 ExtraTreesClassifier 

 ExtraTreesRegressor 

 GradientBoostingClassifier 

 GradientBoostingRegressor 

 HistGradientBoostingClassifier 

 HistGradientBoostingRegressor 

 IsolationForest 

 RandomForestClassifier 

 RandomForestRegressor 

 RandomTreesEmbedding 

 StackingClassifier 

 StackingRegressor 

 VotingClassifier 

 VotingRegressor 

 sklearn.exceptions 
 ConvergenceWarning 

 DataConversionWarning 

 DataDimensionalityWarning 

 EfficiencyWarning 

 FitFailedWarning 

 InconsistentVersionWarning 

 NotFittedError 

 UndefinedMetricWarning 

 EstimatorCheckFailedWarning 

 sklearn.experimental 
 enable_halving_search_cv 

 enable_iterative_imputer 

 sklearn.feature_extraction 
 DictVectorizer 

 FeatureHasher 

 PatchExtractor 

 extract_patches_2d 

 grid_to_graph 

 img_to_graph 

 reconstruct_from_patches_2d 

 CountVectorizer 

 HashingVectorizer 

 TfidfTransformer 

 TfidfVectorizer 

 sklearn.feature_selection 
 GenericUnivariateSelect 

 RFE 

 RFECV 

 SelectFdr 

 SelectFpr 

 SelectFromModel 

 SelectFwe 

 SelectKBest 

 SelectPercentile 

 SelectorMixin 

 SequentialFeatureSelector 

 VarianceThreshold 

 chi2 

 f_classif 

 f_regression 

 mutual_info_classif 

 mutual_info_regression 

 r_regression 

 sklearn.frozen 
 FrozenEstimator 

 sklearn.gaussian_process 
 GaussianProcessClassifier 

 GaussianProcessRegressor 

 CompoundKernel 

 ConstantKernel 

 DotProduct 

 ExpSineSquared 

 Exponentiation 

 Hyperparameter 

 Kernel 

 Matern 

 PairwiseKernel 

 Product 

 RBF 

 RationalQuadratic 

 Sum 

 WhiteKernel 

 sklearn.impute 
 IterativeImputer 

 KNNImputer 

 MissingIndicator 

 SimpleImputer 

 sklearn.inspection 
 partial_dependence 

 permutation_importance 

 DecisionBoundaryDisplay 

 PartialDependenceDisplay 

 sklearn.isotonic 
 IsotonicRegression 

 check_increasing 

 isotonic_regression 

 sklearn.kernel_approximation 
 AdditiveChi2Sampler 

 Nystroem 

 PolynomialCountSketch 

 RBFSampler 

 SkewedChi2Sampler 

 sklearn.kernel_ridge 
 KernelRidge 

 sklearn.linear_model 
 LogisticRegression 

 LogisticRegressionCV 

 PassiveAggressiveClassifier 

 Perceptron 

 RidgeClassifier 

 RidgeClassifierCV 

 SGDClassifier 

 SGDOneClassSVM 

 LinearRegression 

 Ridge 

 RidgeCV 

 SGDRegressor 

 ElasticNet 

 ElasticNetCV 

 Lars 

 LarsCV 

 Lasso 

 LassoCV 

 LassoLars 

 LassoLarsCV 

 LassoLarsIC 

 OrthogonalMatchingPursuit 

 OrthogonalMatchingPursuitCV 

 ARDRegression 

 BayesianRidge 

 MultiTaskElasticNet 

 MultiTaskElasticNetCV 

 MultiTaskLasso 

 MultiTaskLassoCV 

 HuberRegressor 

 QuantileRegressor 

 RANSACRegressor 

 TheilSenRegressor 

 GammaRegressor 

 PoissonRegressor 

 TweedieRegressor 

 PassiveAggressiveRegressor 

 enet_path 

 lars_path 

 lars_path_gram 

 lasso_path 

 orthogonal_mp 

 orthogonal_mp_gram 

 ridge_regression 

 sklearn.manifold 
 ClassicalMDS 

 Isomap 

 LocallyLinearEmbedding 

 MDS 

 SpectralEmbedding 

 TSNE 

 locally_linear_embedding 

 smacof 

 spectral_embedding 

 trustworthiness 

 sklearn.metrics 
 check_scoring 

 get_scorer 

 get_scorer_names 

 make_scorer 

 accuracy_score 

 auc 

 average_precision_score 

 balanced_accuracy_score 

 brier_score_loss 

 class_likelihood_ratios 

 classification_report 

 cohen_kappa_score 

 confusion_matrix 

 confusion_matrix_at_thresholds 

 d2_brier_score 

 d2_log_loss_score 

 dcg_score 

 det_curve 

 f1_score 

 fbeta_score 

 hamming_loss 

 hinge_loss 

 jaccard_score 

 log_loss 

 matthews_corrcoef 

 multilabel_confusion_matrix 

 ndcg_score 

 precision_recall_curve 

 precision_recall_fscore_support 

 precision_score 

 recall_score 

 roc_auc_score 

 roc_curve 

 top_k_accuracy_score 

 zero_one_loss 

 d2_absolute_error_score 

 d2_pinball_score 

 d2_tweedie_score 

 explained_variance_score 

 max_error 

 mean_absolute_error 

 mean_absolute_percentage_error 

 mean_gamma_deviance 

 mean_pinball_loss 

 mean_poisson_deviance 

 mean_squared_error 

 mean_squared_log_error 

 mean_tweedie_deviance 

 median_absolute_error 

 r2_score 

 root_mean_squared_error 

 root_mean_squared_log_error 

 coverage_error 

 label_ranking_average_precision_score 

 label_ranking_loss 

 adjusted_mutual_info_score 

 adjusted_rand_score 

 calinski_harabasz_score 

 contingency_matrix 

 pair_confusion_matrix 

 completeness_score 

 davies_bouldin_score 

 fowlkes_mallows_score 

 homogeneity_completeness_v_measure 

 homogeneity_score 

 mutual_info_score 

 normalized_mutual_info_score 

 rand_score 

 silhouette_samples 

 silhouette_score 

 v_measure_score 

 consensus_score 

 DistanceMetric 

 additive_chi2_kernel 

 chi2_kernel 

 cosine_distances 

 cosine_similarity 

 distance_metrics 

 euclidean_distances 

 haversine_distances 

 kernel_metrics 

 laplacian_kernel 

 linear_kernel 

 manhattan_distances 

 nan_euclidean_distances 

 paired_cosine_distances 

 paired_distances 

 paired_euclidean_distances 

 paired_manhattan_distances 

 pairwise_kernels 

 polynomial_kernel 

 rbf_kernel 

 sigmoid_kernel 

 pairwise_distances 

 pairwise_distances_argmin 

 pairwise_distances_argmin_min 

 pairwise_distances_chunked 

 ConfusionMatrixDisplay 

 DetCurveDisplay 

 PrecisionRecallDisplay 

 PredictionErrorDisplay 

 RocCurveDisplay 

 sklearn.mixture 
 BayesianGaussianMixture 

 GaussianMixture 

 sklearn.model_selection 
 GroupKFold 

 GroupShuffleSplit 

 KFold 

 LeaveOneGroupOut 

 LeaveOneOut 

 LeavePGroupsOut 

 LeavePOut 

 PredefinedSplit 

 RepeatedKFold 

 RepeatedStratifiedKFold 

 ShuffleSplit 

 StratifiedGroupKFold 

 StratifiedKFold 

 StratifiedShuffleSplit 

 TimeSeriesSplit 

 check_cv 

 train_test_split 

 GridSearchCV 

 HalvingGridSearchCV 

 HalvingRandomSearchCV 

 ParameterGrid 

 ParameterSampler 

 RandomizedSearchCV 

 FixedThresholdClassifier 

 TunedThresholdClassifierCV 

 cross_val_predict 

 cross_val_score 

 cross_validate 

 learning_curve 

 permutation_test_score 

 validation_curve 

 LearningCurveDisplay 

 ValidationCurveDisplay 

 sklearn.multiclass 
 OneVsOneClassifier 

 OneVsRestClassifier 

 OutputCodeClassifier 

 sklearn.multioutput 
 ClassifierChain 

 MultiOutputClassifier 

 MultiOutputRegressor 

 RegressorChain 

 sklearn.naive_bayes 
 BernoulliNB 

 CategoricalNB 

 ComplementNB 

 GaussianNB 

 MultinomialNB 

 sklearn.neighbors 
 BallTree 

 KDTree 

 KNeighborsClassifier 

 KNeighborsRegressor 

 KNeighborsTransformer 

 KernelDensity 

 LocalOutlierFactor 

 NearestCentroid 

 NearestNeighbors 

 NeighborhoodComponentsAnalysis 

 RadiusNeighborsClassifier 

 RadiusNeighborsRegressor 

 RadiusNeighborsTransformer 

 kneighbors_graph 

 radius_neighbors_graph 

 sort_graph_by_row_values 

 sklearn.neural_network 
 BernoulliRBM 

 MLPClassifier 

 MLPRegressor 

 sklearn.pipeline 
 FeatureUnion 

 Pipeline 

 make_pipeline 

 make_union 

 sklearn.preprocessing 
 Binarizer 

 FunctionTransformer 

 KBinsDiscretizer 

 KernelCenterer 

 LabelBinarizer 

 LabelEncoder 

 MaxAbsScaler 

 MinMaxScaler 

 MultiLabelBinarizer 

 Normalizer 

 OneHotEncoder 

 OrdinalEncoder 

 PolynomialFeatures 

 PowerTransformer 

 QuantileTransformer 

 RobustScaler 

 SplineTransformer 

 StandardScaler 

 TargetEncoder 

 add_dummy_feature 

 binarize 

 label_binarize 

 maxabs_scale 

 minmax_scale 

 normalize 

 power_transform 

 quantile_transform 

 robust_scale 

 scale 

 sklearn.random_projection 
 GaussianRandomProjection 

 SparseRandomProjection 

 johnson_lindenstrauss_min_dim 

 sklearn.semi_supervised 
 LabelPropagation 

 LabelSpreading 

 SelfTrainingClassifier 

 sklearn.svm 
 LinearSVC 

 LinearSVR 

 NuSVC 

 NuSVR 

 OneClassSVM 

 SVC 

 SVR 

 l1_min_c 

 sklearn.tree 
 DecisionTreeClassifier 

 DecisionTreeRegressor 

 ExtraTreeClassifier 

 ExtraTreeRegressor 

 export_graphviz 

 export_text 

 plot_tree 

 sklearn.utils 
 Bunch 

 _safe_indexing 

 as_float_array 

 assert_all_finite 

 deprecated 

 estimator_html_repr 

 gen_batches 

 gen_even_slices 

 indexable 

 murmurhash3_32 

 resample 

 safe_mask 

 safe_sqr 

 shuffle 

 Tags 

 InputTags 

 TargetTags 

 ClassifierTags 

 RegressorTags 

 TransformerTags 

 get_tags 

 check_X_y 

 check_array 

 check_consistent_length 

 check_random_state 

 check_scalar 

 check_is_fitted 

 check_memory 

 check_symmetric 

 column_or_1d 

 has_fit_parameter 

 validate_data 

 available_if 

 compute_class_weight 

 compute_sample_weight 

 is_multilabel 

 type_of_target 

 unique_labels 

 density 

 fast_logdet 

 randomized_range_finder 

 randomized_svd 

 safe_sparse_dot 

 weighted_mode 

 incr_mean_variance_axis 

 inplace_column_scale 

 inplace_csr_column_scale 

 inplace_row_scale 

 inplace_swap_column 

 inplace_swap_row 

 mean_variance_axis 

 inplace_csr_row_normalize_l1 

 inplace_csr_row_normalize_l2 

 single_source_shortest_path_length 

 sample_without_replacement 

 min_pos 

 MetadataRequest 

 MetadataRouter 

 MethodMapping 

 get_routing_for_object 

 process_routing 

 all_displays 

 all_estimators 

 all_functions 

 check_estimator 

 parametrize_with_checks 

 estimator_checks_generator 

 Parallel 

 delayed 

 API Reference 

 sklearn.preprocessing 

 StandardScaler 

 StandardScaler # 
 class sklearn.preprocessing. StandardScaler ( * , copy = True , with_mean = True , with_std = True ) [source] # 
 Standardize features by removing the mean and scaling to unit variance. 

 The standard score of a sample x is calculated as: 

 z = (x - u) / s 

 where u is the mean of the training samples or zero if with_mean=False ,
and s is the standard deviation of the training samples or one if with_std=False . 

 Centering and scaling happen independently on each feature by computing
the relevant statistics on the samples in the training set. Mean and
standard deviation are then stored to be used on later data using transform . 

 Standardization of a dataset is a common requirement for many
machine learning estimators: they might behave badly if the
individual features do not more or less look like standard normally
distributed data (e.g. Gaussian with 0 mean and unit variance). 

 For instance many elements used in the objective function of
a learning algorithm (such as the RBF kernel of Support Vector
Machines or the L1 and L2 regularizers of linear models) assume that
all features are centered around 0 and have variance in the same
order. If a feature has a variance that is orders of magnitude larger
than others, it might dominate the objective function and make the
estimator unable to learn from other features correctly as expected. 

 StandardScaler is sensitive to outliers, and the features may scale
differently from each other in the presence of outliers. For an example
visualization, refer to Compare StandardScaler with other scalers . 

 This scaler can also be applied to sparse CSR or CSC matrices by passing with_mean=False to avoid breaking the sparsity structure of the data. 

 Read more in the User Guide . 
 Parameters : copy bool, default=True 
 If False, try to avoid a copy and do inplace scaling instead.
This is not guaranteed to always work inplace; e.g. if the data is
not a NumPy array or scipy.sparse CSR matrix, a copy may still be
returned. 
 with_mean bool, default=True 
 If True, center the data before scaling.
This does not work (and will raise an exception) when attempted on
sparse matrices, because centering them entails building a dense
matrix which in common use cases is likely to be too large to fit in
memory. 
 with_std bool, default=True 
 If True, scale the data to unit variance (or equivalently,
unit standard deviation). 
 Attributes : scale_ ndarray of shape (n_features,) or None 
 Per feature relative scaling of the data to achieve zero mean and unit
variance. Generally this is calculated using np.sqrt(var_) . If a
variance is zero, we can’t achieve unit variance, and the data is left
as-is, giving a scaling factor of 1. scale_ is equal to None when with_std=False . 

 Added in version 0.17: scale_ 

 mean_ ndarray of shape (n_features,) or None 
 The mean value for each feature in the training set.
Equal to None when with_mean=False and with_std=False . 
 var_ ndarray of shape (n_features,) or None 
 The variance for each feature in the training set. Used to compute scale_ . Equal to None when with_mean=False and with_std=False . 
 n_features_in_ int 
 Number of features seen during fit . 

 Added in version 0.24. 

 feature_names_in_ ndarray of shape ( n_features_in_ ,) 
 Names of features seen during fit . Defined only when X has feature names that are all strings. 

 Added in version 1.0. 

 n_samples_seen_ int or ndarray of shape (n_features,) 
 The number of samples processed by the estimator for each feature.
If there are no missing samples, the n_samples_seen will be an
integer, otherwise it will be an array of dtype int. If sample_weights are used it will be a float (if no missing data)
or an array of dtype float that sums the weights seen so far.
Will be reset on new calls to fit, but increments across partial_fit calls. 

 See also 
 scale 
 Equivalent function without the estimator API. 
 PCA 
 Further removes the linear correlation across features with ‘whiten=True’. 

 Notes 

 NaNs are treated as missing values: disregarded in fit, and maintained in
transform. 

 We use a biased estimator for the standard deviation, equivalent to numpy.std(x, ddof=0) . Note that the choice of ddof is unlikely to
affect model performance. 

 Examples 

 >>> from sklearn.preprocessing import StandardScaler >>> data = [[ 0 , 0 ], [ 0 , 0 ], [ 1 , 1 ], [ 1 , 1 ]] >>> scaler = StandardScaler () >>> print ( scaler . fit ( data )) StandardScaler() >>> print ( scaler . mean_ ) [0.5 0.5] >>> print ( scaler . transform ( data )) [[-1. -1.] [-1. -1.] [ 1. 1.] [ 1. 1.]] >>> print ( scaler . transform ([[ 2 , 2 ]])) [[3. 3.]] 

 fit ( X , y = None , sample_weight = None ) [source] # 
 Compute the mean and std to be used for later scaling. 
 Parameters : X {array-like, sparse matrix} of shape (n_samples, n_features) 
 The data used to compute the mean and standard deviation
used for later scaling along the features axis. 
 y None 
 Ignored. 
 sample_weight array-like of shape (n_samples,), default=None 
 Individual weights for each sample. 

 Added in version 0.24: parameter sample_weight support to StandardScaler. 

 Returns : self object 
 Fitted scaler. 
 fit_transform ( X , y = None , ** fit_params ) [source] # 
 Fit to data, then transform it. 

 Fits transformer to X and y with optional parameters fit_params and returns a transformed version of X . 
 Parameters : X array-like of shape (n_samples, n_features) 
 Input samples. 
 y array-like of shape (n_samples,) or (n_samples, n_outputs), default=None 
 Target values (None for unsupervised transformations). 
 **fit_params dict 
 Additional fit parameters.
Pass only if the estimator accepts additional params in its fit method. 
 Returns : X_new ndarray array of shape (n_samples, n_features_new) 
 Transformed array. 
 get_feature_names_out ( input_features = None ) [source] # 
 Get output feature names for transformation. 
 Parameters : input_features array-like of str or None, default=None 
 Input features. 

 If input_features is None , then feature_names_in_ is
used as feature names in. If feature_names_in_ is not defined,
then the following input feature names are generated: ["x0", "x1", ..., "x(n_features_in_ - 1)"] . 

 If input_features is an array-like, then input_features must
match feature_names_in_ if feature_names_in_ is defined. 

 Returns : feature_names_out ndarray of str objects 
 Same as input features. 
 get_metadata_routing ( ) [source] # 
 Get metadata routing of this object. 

 Please check User Guide on how the routing
mechanism works. 
 Returns : routing MetadataRequest 
 A MetadataRequest encapsulating
routing information. 
 get_params ( deep = True ) [source] # 
 Get parameters for this estimator. 
 Parameters : deep bool, default=True 
 If True, will return the parameters for this estimator and
contained subobjects that are estimators. 
 Returns : params dict 
 Parameter names mapped to their values. 
 inverse_transform ( X , copy = None ) [source] # 
 Scale back the data to the original representation. 
 Parameters : X {array-like, sparse matrix} of shape (n_samples, n_features) 
 The data used to scale along the features axis. 
 copy bool, default=None 
 Copy the input X or not. 
 Returns : X_original {ndarray, sparse matrix} of shape (n_samples, n_features) 
 Transformed array. 
 partial_fit ( X , y = None , sample_weight = None ) [source] # 
 Online computation of mean and std on X for later scaling. 

 All of X is processed as a single batch. This is intended for cases
when fit is not feasible due to very large number of n_samples or because X is read from a continuous stream. 

 The algorithm for incremental mean and std is given in Equation 1.5a,b
in Chan, Tony F., Gene H. Golub, and Randall J. LeVeque. “Algorithms
for computing the sample variance: Analysis and recommendations.”
The American Statistician 37.3 (1983): 242-247: 
 Parameters : X {array-like, sparse matrix} of shape (n_samples, n_features) 
 The data used to compute the mean and standard deviation
used for later scaling along the features axis. 
 y None 
 Ignored. 
 sample_weight array-like of shape (n_samples,), default=None 
 Individual weights for each sample. 

 Added in version 0.24: parameter sample_weight support to StandardScaler. 

 Returns : self object 
 Fitted scaler. 
 set_fit_request ( * , sample_weight : bool | None | str = '$UNCHANGED$' ) → StandardScaler [source] # 
 Configure whether metadata should be requested to be passed to the fit method. 

 Note that this method is only relevant when this estimator is used as a
sub-estimator within a meta-estimator and metadata routing is enabled
with enable_metadata_routing=True (see sklearn.set_config ).
Please check the User Guide on how the routing
mechanism works. 

 The options for each parameter are: 

 True : metadata is requested, and passed to fit if provided. The request is ignored if metadata is not provided. 

 False : metadata is not requested and the meta-estimator will not pass it to fit . 

 None : metadata is not requested, and the meta-estimator will raise an error if the user provides it. 

 str : metadata should be passed to the meta-estimator with this given alias instead of the original name. 

 The default ( sklearn.utils.metadata_routing.UNCHANGED ) retains the
existing request. This allows you to change the request for some
parameters and not others. 

 Added in version 1.3. 

 Parameters : sample_weight str, True, False, or None, default=sklearn.utils.metadata_routing.UNCHANGED 
 Metadata routing for sample_weight parameter in fit . 
 Returns : self object 
 The updated object. 
 set_inverse_transform_request ( * , copy : bool | None | str = '$UNCHANGED$' ) → StandardScaler [source] # 
 Configure whether metadata should be requested to be passed to the inverse_transform method. 

 Note that this method is only relevant when this estimator is used as a
sub-estimator within a meta-estimator and metadata routing is enabled
with enable_metadata_routing=True (see sklearn.set_config ).
Please check the User Guide on how the routing
mechanism works. 

 The options for each parameter are: 

 True : metadata is requested, and passed to inverse_transform if provided. The request is ignored if metadata is not provided. 

 False : metadata is not requested and the meta-estimator will not pass it to inverse_transform . 

 None : metadata is not requested, and the meta-estimator will raise an error if the user provides it. 

 str : metadata should be passed to the meta-estimator with this given alias instead of the original name. 

 The default ( sklearn.utils.metadata_routing.UNCHANGED ) retains the
existing request. This allows you to change the request for some
parameters and not others. 

 Added in version 1.3. 

 Parameters : copy str, True, False, or None, default=sklearn.utils.metadata_routing.UNCHANGED 
 Metadata routing for copy parameter in inverse_transform . 
 Returns : self object 
 The updated object. 
 set_output ( * , transform = None ) [source] # 
 Set output container. 

 See Introducing the set_output API for an example on how to use the API. 
 Parameters : transform {“default”, “pandas”, “polars”}, default=None 
 Configure output of transform and fit_transform . 

 "default" : Default output format of a transformer 

 "pandas" : DataFrame output 

 "polars" : Polars output 

 None : Transform configuration is unchanged 

 Added in version 1.4: "polars" option was added. 

 Returns : self estimator instance 
 Estimator instance. 
 set_params ( ** params ) [source] # 
 Set the parameters of this estimator. 

 The method works on simple estimators as well as on nested objects
(such as Pipeline ). The latter have
parameters of the form <component>__<parameter> so that it’s
possible to update each component of a nested object. 
 Parameters : **params dict 
 Estimator parameters. 
 Returns : self estimator instance 
 Estimator instance. 
 set_partial_fit_request ( * , sample_weight : bool | None | str = '$UNCHANGED$' ) → StandardScaler [source] # 
 Configure whether metadata should be requested to be passed to the partial_fit method. 

 Note that this method is only relevant when this estimator is used as a
sub-estimator within a meta-estimator and metadata routing is enabled
with enable_metadata_routing=True (see sklearn.set_config ).
Please check the User Guide on how the routing
mechanism works. 

 The options for each parameter are: 

 True : metadata is requested, and passed to partial_fit if provided. The request is ignored if metadata is not provided. 

 False : metadata is not requested and the meta-estimator will not pass it to partial_fit . 

 None : metadata is not requested, and the meta-estimator will raise an error if the user provides it. 

 str : metadata should be passed to the meta-estimator with this given alias instead of the original name. 

 The default ( sklearn.utils.metadata_routing.UNCHANGED ) retains the
existing request. This allows you to change the request for some
parameters and not others. 

 Added in version 1.3. 

 Parameters : sample_weight str, True, False, or None, default=sklearn.utils.metadata_routing.UNCHANGED 
 Metadata routing for sample_weight parameter in partial_fit . 
 Returns : self object 
 The updated object. 
 set_transform_request ( * , copy : bool | None | str = '$UNCHANGED$' ) → StandardScaler [source] # 
 Configure whether metadata should be requested to be passed to the transform method. 

 Note that this method is only relevant when this estimator is used as a
sub-estimator within a meta-estimator and metadata routing is enabled
with enable_metadata_routing=True (see sklearn.set_config ).
Please check the User Guide on how the routing
mechanism works. 

 The options for each parameter are: 

 True : metadata is requested, and passed to transform if provided. The request is ignored if metadata is not provided. 

 False : metadata is not requested and the meta-estimator will not pass it to transform . 

 None : metadata is not requested, and the meta-estimator will raise an error if the user provides it. 

 str : metadata should be passed to the meta-estimator with this given alias instead of the original name. 

 The default ( sklearn.utils.metadata_routing.UNCHANGED ) retains the
existing request. This allows you to change the request for some
parameters and not others. 

 Added in version 1.3. 

 Parameters : copy str, True, False, or None, default=sklearn.utils.metadata_routing.UNCHANGED 
 Metadata routing for copy parameter in transform . 
 Returns : self object 
 The updated object. 
 transform ( X , copy = None ) [source] # 
 Perform standardization by centering and scaling. 
 Parameters : X {array-like, sparse matrix of shape (n_samples, n_features) 
 The data used to scale along the features axis. 
 copy bool, default=None 
 Copy the input X or not. 
 Returns : X_tr {ndarray, sparse matrix} of shape (n_samples, n_features) 
 Transformed array. 

 Gallery examples # 

 Faces recognition example using eigenfaces and SVMs 

 Faces recognition example using eigenfaces and SVMs 

 Prediction Latency 

 Prediction Latency 

 Classifier comparison 

 Classifier comparison 

 Comparing different clustering algorithms on toy datasets 

 Comparing different clustering algorithms on toy datasets 

 Demo of DBSCAN clustering algorithm 

 Demo of DBSCAN clustering algorithm 

 Demo of HDBSCAN clustering algorithm 

 Demo of HDBSCAN clustering algorithm 

 A demo of K-Means clustering on the handwritten digits data 

 A demo of K-Means clustering on the handwritten digits data 

 Comparing different hierarchical linkage methods on toy datasets 

 Comparing different hierarchical linkage methods on toy datasets 

 Column Transformer with Mixed Types 

 Column Transformer with Mixed Types 

 Pipelining: chaining a PCA and a logistic regression 

 Pipelining: chaining a PCA and a logistic regression 

 Principal Component Regression vs Partial Least Squares Regression 

 Principal Component Regression vs Partial Least Squares Regression 

 Factor Analysis (with rotation) to visualize patterns 

 Factor Analysis (with rotation) to visualize patterns 

 Combine predictors using stacking 

 Combine predictors using stacking 

 Visualizing the probabilistic predictions of a VotingClassifier 

 Visualizing the probabilistic predictions of a VotingClassifier 

 Model-based and sequential feature selection 

 Model-based and sequential feature selection 

 Common pitfalls in the interpretation of coefficients of linear models 

 Common pitfalls in the interpretation of coefficients of linear models 

 Comparing Linear Bayesian Regressors 

 Comparing Linear Bayesian Regressors 

 Lasso model selection via information criteria 

 Lasso model selection via information criteria 

 Lasso model selection: AIC-BIC / cross-validation 

 Lasso model selection: AIC-BIC / cross-validation 

 L1 Penalty and Sparsity in Logistic Regression 

 L1 Penalty and Sparsity in Logistic Regression 

 Regularization path of L1- Logistic Regression 

 Regularization path of L1- Logistic Regression 

 Poisson regression and non-normal loss 

 Poisson regression and non-normal loss 

 MNIST classification using multinomial logistic + L1 

 MNIST classification using multinomial logistic + L1 

 Tweedie regression on insurance claims 

 Tweedie regression on insurance claims 

 Visualizations with Display Objects 

 Visualizations with Display Objects 

 Displaying estimators and complex pipelines 

 Displaying estimators and complex pipelines 

 Evaluation of outlier detection estimators 

 Evaluation of outlier detection estimators 

 Advanced Plotting With Partial Dependence 

 Advanced Plotting With Partial Dependence 

 Displaying Pipelines 

 Displaying Pipelines 

 Introducing the set_output API 

 Introducing the set_output API 

 Post-tuning the decision threshold for cost-sensitive learning 

 Post-tuning the decision threshold for cost-sensitive learning 

 Detection error tradeoff (DET) curve 

 Detection error tradeoff (DET) curve 

 Precision-Recall 

 Precision-Recall 

 Post-hoc tuning the cut-off point of decision function 

 Post-hoc tuning the cut-off point of decision function 

 Nearest Neighbors Classification 

 Nearest Neighbors Classification 

 Comparing Nearest Neighbors with and without Neighborhood Components Analysis 

 Comparing Nearest Neighbors with and without Neighborhood Components Analysis 

 Dimensionality Reduction with Neighborhood Components Analysis 

 Dimensionality Reduction with Neighborhood Components Analysis 

 Varying regularization in Multi-layer Perceptron 

 Varying regularization in Multi-layer Perceptron 

 Compare the effect of different scalers on data with outliers 

 Compare the effect of different scalers on data with outliers 

 Feature discretization 

 Feature discretization 

 Importance of Feature Scaling 

 Importance of Feature Scaling 

 Release Highlights for scikit-learn 0.22 

 Release Highlights for scikit-learn 0.22 

 Release Highlights for scikit-learn 0.23 

 Release Highlights for scikit-learn 0.23 

 Release Highlights for scikit-learn 1.0 

 Release Highlights for scikit-learn 1.0 

 Release Highlights for scikit-learn 1.1 

 Release Highlights for scikit-learn 1.1 

 Release Highlights for scikit-learn 1.2 

 Release Highlights for scikit-learn 1.2 

 Release Highlights for scikit-learn 1.4 

 Release Highlights for scikit-learn 1.4 

 Release Highlights for scikit-learn 1.5 

 Release Highlights for scikit-learn 1.5 

 Release Highlights for scikit-learn 1.7 

 Release Highlights for scikit-learn 1.7 

 Release Highlights for scikit-learn 1.8 

 Release Highlights for scikit-learn 1.8 

 RBF SVM parameters 

 RBF SVM parameters 

 SVM-Anova: SVM with univariate feature selection 

 SVM-Anova: SVM with univariate feature selection 

 previous 

 SplineTransformer 

 next 

 TargetEncoder 

 On this page 

 StandardScaler 
 fit 

 fit_transform 

 get_feature_names_out 

 get_metadata_routing 

 get_params 

 inverse_transform 

 partial_fit 

 set_fit_request 

 set_inverse_transform_request 

 set_output 

 set_params 

 set_partial_fit_request 

 set_transform_request 

 transform 

 Gallery examples 

 This Page 

 Show Source 

 © Copyright 2007 - 2026, scikit-learn developers (BSD License).

# train_test_split &#8212; scikit-learn 1.8.0 documentation

Source: https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.train_test_split.html

train_test_split — scikit-learn 1.8.0 documentation 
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

 sklearn.model_selection 

 train_test_split 

 train_test_split # 
 sklearn.model_selection. train_test_split ( * arrays , test_size = None , train_size = None , random_state = None , shuffle = True , stratify = None ) [source] # 
 Split arrays or matrices into random train and test subsets. 

 Quick utility that wraps input validation, next(ShuffleSplit().split(X, y)) , and application to input data
into a single call for splitting (and optionally subsampling) data into a
one-liner. 

 Read more in the User Guide . 
 Parameters : *arrays sequence of indexables with same length / shape[0] 
 Allowed inputs are lists, numpy arrays, scipy-sparse
matrices or pandas dataframes. 
 test_size float or int, default=None 
 If float, should be between 0.0 and 1.0 and represent the proportion
of the dataset to include in the test split. If int, represents the
absolute number of test samples. If None, the value is set to the
complement of the train size. If train_size is also None, it will
be set to 0.25. 
 train_size float or int, default=None 
 If float, should be between 0.0 and 1.0 and represent the
proportion of the dataset to include in the train split. If
int, represents the absolute number of train samples. If None,
the value is automatically set to the complement of the test size. 
 random_state int, RandomState instance or None, default=None 
 Controls the shuffling applied to the data before applying the split.
Pass an int for reproducible output across multiple function calls.
See Glossary . 
 shuffle bool, default=True 
 Whether or not to shuffle the data before splitting. If shuffle=False
then stratify must be None. 
 stratify array-like, default=None 
 If not None, data is split in a stratified fashion, using this as
the class labels.
Read more in the User Guide . 
 Returns : splitting list, length=2 * len(arrays) 
 List containing train-test split of inputs. 

 Added in version 0.16: If the input is sparse, the output will be a scipy.sparse.csr_matrix . Else, output type is the same as the
input type. 

 Examples 

 >>> import numpy as np >>> from sklearn.model_selection import train_test_split >>> X , y = np . arange ( 10 ) . reshape (( 5 , 2 )), range ( 5 ) >>> X array([[0, 1], [2, 3], [4, 5], [6, 7], [8, 9]]) >>> list ( y ) [0, 1, 2, 3, 4] 

 >>> X_train , X_test , y_train , y_test = train_test_split ( ... X , y , test_size = 0.33 , random_state = 42 ) ... >>> X_train array([[4, 5], [0, 1], [6, 7]]) >>> y_train [2, 0, 3] >>> X_test array([[2, 3], [8, 9]]) >>> y_test [1, 4] 

 >>> train_test_split ( y , shuffle = False ) [[0, 1, 2], [3, 4]] 

 >>> from sklearn import datasets >>> iris = datasets . load_iris ( as_frame = True ) >>> X , y = iris [ 'data' ], iris [ 'target' ] >>> X . head () sepal length (cm) sepal width (cm) petal length (cm) petal width (cm) 0 5.1 3.5 1.4 0.2 1 4.9 3.0 1.4 0.2 2 4.7 3.2 1.3 0.2 3 4.6 3.1 1.5 0.2 4 5.0 3.6 1.4 0.2 >>> y . head () 0 0 1 0 2 0 3 0 4 0 ... 

 >>> X_train , X_test , y_train , y_test = train_test_split ( ... X , y , test_size = 0.33 , random_state = 42 ) ... >>> X_train . head () sepal length (cm) sepal width (cm) petal length (cm) petal width (cm) 96 5.7 2.9 4.2 1.3 105 7.6 3.0 6.6 2.1 66 5.6 3.0 4.5 1.5 0 5.1 3.5 1.4 0.2 122 7.7 2.8 6.7 2.0 >>> y_train . head () 96 1 105 2 66 1 0 0 122 2 ... >>> X_test . head () sepal length (cm) sepal width (cm) petal length (cm) petal width (cm) 73 6.1 2.8 4.7 1.2 18 5.7 3.8 1.7 0.3 118 7.7 2.6 6.9 2.3 78 6.0 2.9 4.5 1.5 76 6.8 2.8 4.8 1.4 >>> y_test . head () 73 1 18 0 118 2 78 1 76 1 ... 

 Gallery examples # 

 Image denoising using kernel PCA 

 Image denoising using kernel PCA 

 Faces recognition example using eigenfaces and SVMs 

 Faces recognition example using eigenfaces and SVMs 

 Model Complexity Influence 

 Model Complexity Influence 

 Prediction Latency 

 Prediction Latency 

 Lagged features for time series forecasting 

 Lagged features for time series forecasting 

 Probability calibration of classifiers 

 Probability calibration of classifiers 

 Probability Calibration curves 

 Probability Calibration curves 

 Comparison of Calibration of Classifiers 

 Comparison of Calibration of Classifiers 

 Plot classification probability 

 Plot classification probability 

 Classifier comparison 

 Classifier comparison 

 Recognizing hand-written digits 

 Recognizing hand-written digits 

 Column Transformer with Mixed Types 

 Column Transformer with Mixed Types 

 Effect of transforming the targets in regression model 

 Effect of transforming the targets in regression model 

 Compare cross decomposition methods 

 Compare cross decomposition methods 

 Principal Component Regression vs Partial Least Squares Regression 

 Principal Component Regression vs Partial Least Squares Regression 

 Kernel PCA 

 Kernel PCA 

 Multi-class AdaBoosted Decision Trees 

 Multi-class AdaBoosted Decision Trees 

 Feature transformations with ensembles of trees 

 Feature transformations with ensembles of trees 

 Feature importances with a forest of trees 

 Feature importances with a forest of trees 

 Early stopping in Gradient Boosting 

 Early stopping in Gradient Boosting 

 Gradient Boosting Out-of-Bag estimates 

 Gradient Boosting Out-of-Bag estimates 

 Prediction Intervals for Gradient Boosting Regression 

 Prediction Intervals for Gradient Boosting Regression 

 Gradient Boosting regression 

 Gradient Boosting regression 

 Gradient Boosting regularization 

 Gradient Boosting regularization 

 Features in Histogram Gradient Boosting Trees 

 Features in Histogram Gradient Boosting Trees 

 IsolationForest example 

 IsolationForest example 

 Comparing random forests and the multi-output meta estimator 

 Comparing random forests and the multi-output meta estimator 

 Univariate Feature Selection 

 Univariate Feature Selection 

 Pipeline ANOVA SVM 

 Pipeline ANOVA SVM 

 Examples of Using FrozenEstimator 

 Examples of Using FrozenEstimator 

 Failure of Machine Learning to infer causal effects 

 Failure of Machine Learning to infer causal effects 

 Common pitfalls in the interpretation of coefficients of linear models 

 Common pitfalls in the interpretation of coefficients of linear models 

 Permutation Importance vs Random Forest Feature Importance (MDI) 

 Permutation Importance vs Random Forest Feature Importance (MDI) 

 Permutation Importance with Multicollinear or Correlated Features 

 Permutation Importance with Multicollinear or Correlated Features 

 Scalable learning with polynomial kernel approximation 

 Scalable learning with polynomial kernel approximation 

 L1-based models for Sparse Signals 

 L1-based models for Sparse Signals 

 Non-negative least squares 

 Non-negative least squares 

 Ordinary Least Squares and Ridge Regression 

 Ordinary Least Squares and Ridge Regression 

 Poisson regression and non-normal loss 

 Poisson regression and non-normal loss 

 Early stopping of Stochastic Gradient Descent 

 Early stopping of Stochastic Gradient Descent 

 Multiclass sparse logistic regression on 20newgroups 

 Multiclass sparse logistic regression on 20newgroups 

 MNIST classification using multinomial logistic + L1 

 MNIST classification using multinomial logistic + L1 

 Tweedie regression on insurance claims 

 Tweedie regression on insurance claims 

 Visualizations with Display Objects 

 Visualizations with Display Objects 

 Evaluation of outlier detection estimators 

 Evaluation of outlier detection estimators 

 ROC Curve with Visualization API 

 ROC Curve with Visualization API 

 Introducing the set_output API 

 Introducing the set_output API 

 Evaluate the performance of a classifier with Confusion Matrix 

 Evaluate the performance of a classifier with Confusion Matrix 

 Post-tuning the decision threshold for cost-sensitive learning 

 Post-tuning the decision threshold for cost-sensitive learning 

 Detection error tradeoff (DET) curve 

 Detection error tradeoff (DET) curve 

 Custom refit strategy of a grid search with cross-validation 

 Custom refit strategy of a grid search with cross-validation 

 Class Likelihood Ratios to measure classification performance 

 Class Likelihood Ratios to measure classification performance 

 Precision-Recall 

 Precision-Recall 

 Multiclass Receiver Operating Characteristic (ROC) 

 Multiclass Receiver Operating Characteristic (ROC) 

 Effect of model regularization on training and test error 

 Effect of model regularization on training and test error 

 Multilabel classification using a classifier chain 

 Multilabel classification using a classifier chain 

 Nearest Neighbors Classification 

 Nearest Neighbors Classification 

 Comparing Nearest Neighbors with and without Neighborhood Components Analysis 

 Comparing Nearest Neighbors with and without Neighborhood Components Analysis 

 Dimensionality Reduction with Neighborhood Components Analysis 

 Dimensionality Reduction with Neighborhood Components Analysis 

 Varying regularization in Multi-layer Perceptron 

 Varying regularization in Multi-layer Perceptron 

 Visualization of MLP weights on MNIST 

 Visualization of MLP weights on MNIST 

 Restricted Boltzmann Machine features for digit classification 

 Restricted Boltzmann Machine features for digit classification 

 Feature discretization 

 Feature discretization 

 Map data to a normal distribution 

 Map data to a normal distribution 

 Importance of Feature Scaling 

 Importance of Feature Scaling 

 Target Encoder’s Internal Cross fitting 

 Target Encoder's Internal Cross fitting 

 Release Highlights for scikit-learn 0.22 

 Release Highlights for scikit-learn 0.22 

 Release Highlights for scikit-learn 0.23 

 Release Highlights for scikit-learn 0.23 

 Release Highlights for scikit-learn 0.24 

 Release Highlights for scikit-learn 0.24 

 Release Highlights for scikit-learn 1.4 

 Release Highlights for scikit-learn 1.4 

 Release Highlights for scikit-learn 1.5 

 Release Highlights for scikit-learn 1.5 

 Release Highlights for scikit-learn 1.7 

 Release Highlights for scikit-learn 1.7 

 Semi-supervised Classification on a Text Dataset 

 Semi-supervised Classification on a Text Dataset 

 Post pruning decision trees with cost complexity pruning 

 Post pruning decision trees with cost complexity pruning 

 Understanding the decision tree structure 

 Understanding the decision tree structure 

 previous 

 check_cv 

 next 

 GridSearchCV 

 On this page 

 train_test_split 

 Gallery examples 

 This Page 

 Show Source 

 © Copyright 2007 - 2026, scikit-learn developers (BSD License).

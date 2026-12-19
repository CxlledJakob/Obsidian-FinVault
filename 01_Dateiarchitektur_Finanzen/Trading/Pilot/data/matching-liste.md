# Matching-Liste

Je Buchordner unter `Trading/Pilot/blocks/` steht hier das Inhaltsverzeichnis des Buchs. Der Chat `leere-begriffe-fuellen` sucht darin die Kapitel, in denen ein leerer Begriff behandelt sein kann.

- Die Überschrift `## ordnername` nicht ändern. Über sie findet das Skript die Fragmente.
- Eine Zeile je Kapitel oder Unterkapitel. Die Zahl am Zeilenende ist die Seite im PDF. Das ist dieselbe Zählung wie in den Fragmentnamen `-pAAA-pBBB`. Die gedruckte Seitenzahl des Buchs weicht davon ab.
- Steht am Zeilenende keine Zahl, ließ sich die Seite nicht sicher bestimmen.
- Grundlage sind die Inhaltsverzeichnisse der 39 Bücher vom 19.12.2026. Gedruckte Seitenzahlen sind über die Seitenzahlen im Seitenkopf der Fragmente in PDF-Seiten umgerechnet. Hat ein Buch keine gedruckten Seitenzahlen, steht die Seite, auf der die Überschrift im Text beginnt.

## a-complete-guide-to-volume-price-analysis-pdf

Titel: A Complete Guide to Volume Price Analysis
Seiten im PDF: 157

```text
Foreward 7
Chapter One : There’s Nothing New In Trading 9
Chapter Two : Why Volume 18
Chapter Three : The Right Price 24
Chapter Four : Volume Price Analysis - First Principles 34
Chapter Five : Volume Price Analysis - Building The Picture 51
Chapter Six : Volume Price Analysis - The Next Level 73
Chapter Seven : Support And Resistance Explained 90
Chapter Eight : Dynamic Trends And Trend Lines 105
Chapter Nine : Volume At Price (VAP) 114
Chapter Ten : Volume Price Analysis Examples 123
Chapter Eleven : Putting It All Together 140
Chapter Twelve : Volume And Price - The Next Generation 151
Acknowledgments & Trader Resources
```

## advances-in-financial-machine-learning-pdf

Titel: Advances in Financial Machine Learning
Seiten im PDF: 393

```text
About the Author PREAMBLE 28
1 Financial Machine Learning as a Distinct Subject 30
1.1 Motivation 30
1.2 The Main Reason Financial Machine Learning Projects Usually Fail 31
1.2.1 The Sisyphus Paradigm 31
1.2.2 The Meta-Strategy Paradigm 32
1.3 Book Structure 33
1.3.1 Structure by Production Chain 33
1.3.2 Structure by Strategy Component 36
1.3.3 Structure by Common Pitfall 39
1.4 Target Audience 39
1.5 Requisites 40
1.6 FAQs 41
1.7 Acknowledgments 45
Exercises 46
References 47
Bibliography 47
PART 1 DATA ANALYSIS 48
2 Financial Data Structures 50
2.1 Motivation 50
2.2 Essential Types of Financial Data 50
2.2.1 Fundamental Data 50
2.2.2 Market Data 51
2.2.3 Analytics 52
2.2.4 Alternative Data 52
2.3 Bars 52
2.3.1 Standard Bars 53
2.3.2 Information-Driven Bars 56
2.4 Dealing with Multi-Product Series 59
2.4.1 The ETF Trick 60
2.4.2 PCA Weights 62
2.4.3 Single Future Roll 63
2.5 Sampling Features 65
2.5.1 Sampling for Reduction 65
2.5.2 Event-Based Sampling 65
Exercises 67
References 68
3 Labeling 70
3.1 Motivation 70
3.2 The Fixed-Time Horizon Method 70
3.3 Computing Dynamic Thresholds 71
3.4 The Triple-Barrier Method 72
3.5 Learning Side and Size 75
3.6 Meta-Labeling 77
3.7 How to Use Meta-Labeling 78
3.8 The Quantamental Way 80
3.9 Dropping Unnecessary Labels 81
Exercises 82
Bibliography 83
4 Sample Weights 86
4.1 Motivation 86
4.2 Overlapping Outcomes 86
4.3 Number of Concurrent Labels 87
4.4 Average Uniqueness of a Label 88
4.5 Bagging Classifiers and Uniqueness 89
4.5.1 Sequential Bootstrap 90
4.5.2 Implementation of Sequential Bootstrap 91
4.5.3 A Numerical Example 92
4.5.4 Monte Carlo Experiments 93
4.6 Return Attribution 95
4.7 Time Decay 97
4.8 Class Weights 98
Exercises 99
References 100
Bibliography 100
5 Fractionally Differentiated Features 102
5.1 Motivation 102
5.2 The Stationarity vs. Memory Dilemma 102
5.3 Literature Review 103
5.4 The Method 104
5.4.1 Long Memory 104
5.4.2 Iterative Estimation 105
5.4.3 Convergence 107
5.5 Implementation 107
5.5.1 Expanding Window 107
5.5.2 Fixed-Width Window Fracdiff 109
5.6 Stationarity with Maximum Memory Preservation 111
5.7 Conclusion 115
Exercises 115
References 116
Bibliography 116
PART 2 MODELLING 118
6 Ensemble Methods 120
6.1 Motivation 120
6.2 The Three Sources of Errors 120
6.3 Bootstrap Aggregation 121
6.3.1 Variance Reduction 121
6.3.2 Improved Accuracy 123
6.3.3 Observation Redundancy 124
6.4 Random Forest 125
6.5 Boosting 126
6.6 Bagging vs. Boosting in Finance 127
6.7 Bagging for Scalability 128
Exercises 128
References 129
Bibliography 129
7 Cross-Validation in Finance 130
7.1 Motivation 130
7.2 The Goal of Cross-Validation 130
7.3 Why K-Fold CV Fails in Finance 131
7.4 A Solution: Purged K-Fold CV 132
7.4.1 Purging the Training Set 132
7.4.2 Embargo 134
7.4.3 The Purged K-Fold Class 135
7.5 Bugs in Sklearn’s Cross-Validation 136
Exercises 137
Bibliography 138
8 Feature Importance 140
8.1 Motivation 140
8.2 The Importance of Feature Importance 140
8.3 Feature Importance with Substitution Effects 141
8.3.1 Mean Decrease Impurity 141
8.3.2 Mean Decrease Accuracy 143
8.4 Feature Importance without Substitution Effects 144
8.4.1 Single Feature Importance 144
8.4.2 Orthogonal Features 145
8.5 Parallelized vs. Stacked Feature Importance 148
8.6 Experiments with Synthetic Data 149
Exercises 154
References 154
9 Hyper-Parameter Tuning with Cross-Validation 156
9.1 Motivation 156
9.2 Grid Search Cross-Validation 156
9.3 Randomized Search Cross-Validation 158
9.3.1 Log-Uniform Distribution 159
9.4 Scoring and Hyper-parameter Tuning 161
Exercises 162
References 163
Bibliography 164
PART 3 BACKTESTING 166
10 Bet Sizing 168
10.1 Motivation 168
10.2 Strategy-Independent Bet Sizing Approaches 168
10.3 Bet Sizing from Predicted Probabilities 169
10.4 Averaging Active Bets 171
10.5 Size Discretization 171
10.6 Dynamic Bet Sizes and Limit Prices 172
Exercises 175
References 176
Bibliography 176
11 The Dangers of Backtesting 178
11.1 Motivation 178
11.2 Mission Impossible: The Flawless Backtest 178
11.3 Even If Your Backtest Is Flawless, It Is Probably Wrong 179
11.4 Backtesting Is Not a Research Tool 180
11.5 A Few General Recommendations 180
11.6 Strategy Selection 182
Exercises 185
References 185
Bibliography 186
12 Backtesting through Cross-Validation 188
12.1 Motivation 188
12.2 The Walk-Forward Method 188
12.2.1 Pitfalls of the Walk-Forward Method 189
12.3 The Cross-Validation Method 189
12.4 The Combinatorial Purged Cross-Validation Method 190
12.4.1 Combinatorial Splits 191
12.4.2 The Combinatorial Purged Cross-Validation Backtesting Algorithm 192
12.4.3 A Few Examples 192
12.5 How Combinatorial Purged Cross-Validation Addresses Backtest Overfitting 193
Exercises 194
References 195
13 Backtesting on Synthetic Data 196
13.1 Motivation 196
13.2 Trading Rules 196
13.3 The Problem 197
13.4 Our Framework 199
13.5 Numerical Determination of Optimal Trading Rules 200
13.5.1 The Algorithm 200
13.5.2 Implementation 201
13.6 Experimental Results 203
13.6.1 Cases with Zero Long-Run Equilibrium 204
13.6.2 Cases with Positive Long-Run Equilibrium 207
13.6.3 Cases with Negative Long-Run Equilibrium 209
13.7 Conclusion 219
Exercises 219
References 220
14 Backtest Statistics 222
14.1 Motivation 222
14.2 Types of Backtest Statistics 222
14.3 General Characteristics 223
14.4 Performance 225
14.4.1 Time-Weighted Rate of Return 225
14.5 Runs 226
14.5.1 Returns Concentration 226
14.5.2 Drawdown and Time under Water 228
14.5.3 Runs Statistics for Performance Evaluation 228
14.6 Implementation Shortfall 229
14.7 Efficiency 230
14.7.1 The Sharpe Ratio 230
14.7.2 The Probabilistic Sharpe Ratio 230
14.7.3 The Deflated Sharpe Ratio 231
14.7.4 Efficiency Statistics 232
14.8 Classification Scores 233
14.9 Attribution 234
Exercises 235
References 236
Bibliography 236
15 Understanding Strategy Risk 238
15.1 Motivation 238
15.2 Symmetric Payouts 238
15.3 Asymmetric Payouts 240
15.4 The Probability of Strategy Failure 243
15.4.1 Algorithm 244
15.4.2 Implementation 244
Exercises 246
References 247
16 Machine Learning Asset Allocation 248
16.1 Motivation 248
16.2 The Problem with Convex Portfolio Optimization 248
16.3 Markowitz’s Curse 249
16.4 From Geometric to Hierarchical Relationships 250
16.4.1 Tree Clustering 251
16.4.2 Quasi-Diagonalization 256
16.4.3 Recursive Bisection 256
16.5 A Numerical Example 258
16.6 Out-of-Sample Monte Carlo Simulations 261
16.7 Further Research 263
16.8 Conclusion 265
Appendices 266
16.A.1 Correlation-based Metric 266
16.A.2 Inverse Variance Allocation 266
16.A.3 Reproducing the Numerical Example 267
16.A.4 Reproducing the Monte Carlo Experiment 269
Exercises 271
References 272
PART 4 USEFUL FINANCIAL FEATURES 274
17 Structural Breaks 276
17.1 Motivation 276
17.2 Types of Structural Break Tests 276
17.3 CUSUM Tests 277
17.3.1 Brown-Durbin-Evans CUSUM Test on Recursive Residuals 277
17.3.2 Chu-Stinchcombe-White CUSUM Test on Levels 278
17.4 Explosiveness Tests 278
17.4.1 Chow-Type Dickey-Fuller Test 278
17.4.2 Supremum Augmented Dickey-Fuller 279
17.4.3 Suband Super-Martingale Tests 286
Exercises 288
References 288
18 Entropy Features 290
18.1 Motivation 290
18.2 Shannon’s Entropy 290
18.3 The Plug-in (or Maximum Likelihood) Estimator 291
18.4 Lempel-Ziv Estimators 292
18.5 Encoding Schemes 296
18.5.1 Binary Encoding 297
18.5.2 Quantile Encoding 297
18.5.3 Sigma Encoding 297
18.6 Entropy of a Gaussian Process 298
18.7 Entropy and the Generalized Mean 298
18.8 A Few Financial Applications of Entropy 302
18.8.1 Market Efficiency 302
18.8.2 Maximum Entropy Generation 302
18.8.3 Portfolio Concentration 302
18.8.4 Market Microstructure 303
Exercises 304
References 305
Bibliography 306
19 Microstructural Features 308
19.1 Motivation 308
19.2 Review of the Literature 308
19.3 First Generation: Price Sequences 309
19.3.1 The Tick Rule 309
19.3.2 The Roll Model 309
19.3.3 High-Low Volatility Estimator 310
19.3.4 Corwin and Schultz 311
19.4 Second Generation: Strategic Trade Models 313
19.4.1 Kyle’s Lambda 313
19.4.2 Amihud’s Lambda 315
19.4.3 Hasbrouck’s Lambda 316
19.5 Third Generation: Sequential Trade Models 317
19.5.1 Probability of Information-based Trading 317
19.5.2 Volume-Synchronized Probability of Informed Trading 319
19.6 Additional Features from Microstructural Datasets 320
19.6.1 Distibution of Order Sizes 320
19.6.2 Cancellation Rates, Limit Orders, Market Orders 320
19.6.3 Time-Weighted Average Price Execution Algorithms 321
19.6.4 Options Markets 322
19.6.5 Serial Correlation of Signed Order Flow 322
19.7 What Is Microstructural Information? 322
Exercises 323
References 325
PART 5 HIGH-PERFORMANCE COMPUTING RECIPES 328
20 Multiprocessing and Vectorization 330
20.1 Motivation 330
20.2 Vectorization Example 330
20.3 Single-Thread vs. Multithreading vs. Multiprocessing 331
20.4 Atoms and Molecules 333
20.4.1 Linear Partitions 333
20.4.2 Two-Nested Loops Partitions 334
20.5 Multiprocessing Engines 336
20.5.1 Preparing the Jobs 336
20.5.2 Asynchronous Calls 338
20.5.3 Unwrapping the Callback 339
20.5.4 Pickle/Unpickle Objects 340
20.5.5 Output Reduction 340
20.6 Multiprocessing Example 342
Exercises 343
Reference 344
Bibliography 344
21 Brute Force and Quantum Computers 346
21.1 Motivation 346
21.2 Combinatorial Optimization 346
21.3 The Objective Function 347
21.4 The Problem 348
21.5 An Integer Optimization Approach 348
21.5.1 Pigeonhole Partitions 348
21.5.2 Feasible Static Solutions 350
21.5.3 Evaluating Trajectories 350
21.6 A Numerical Example 352
21.6.1 Random Matrices 352
21.6.2 Static Solution 353
21.6.3 Dynamic Solution 354
Exercises 354
References 355
22 High-Performance Computational Intelligence and Forecasting Technologies 356
Kesheng Wu and Horst D. Simon
22.1 Motivation 356
22.2 Regulatory Response to the Flash Crash of 2010 356
22.3 Background 357
22.4 HPC Hardware 358
22.5 HPC Software 362
22.5.1 Message Passing Interface 362
22.5.2 Hierarchical Data Format 5 363
22.5.3 In Situ Processing 363
22.5.4 Convergence 364
22.6 Use Cases 364
22.6.1 Supernova Hunting 364
22.6.2 Blobs in Fusion Plasma 365
22.6.3 Intraday Peak Electricity Usage 367
22.6.4 The Flash Crash of 2010 368
22.6.5 Volume-synchronized Probability of Informed Trading Calibration 373
22.6.6 Revealing High Frequency Events with Non-uniform Fast Fourier Transform 374
22.7 Summary and Call for Participation 376
22.8 Acknowledgments 377
References 377
Index 380
```

## algorithmic-trading

Titel: Algorithmic Trading: Winning Strategies and Their Rationale
Seiten im PDF: 225

```text
Preface
CHAPTER 1 Backtesting and Automated Execution 19
CHAPTER 2 The Basics of Mean Reversion 57
CHAPTER 3 Implementing Mean Reversion Strategies 81
CHAPTER 4 Mean Reversion of Stocks and ETFs 105
CHAPTER 5 Mean Reversion of Currencies and Futures 125
CHAPTER 6 Interday Momentum Strategies 151
CHAPTER 7 Intraday Momentum Strategies 173
CHAPTER 8 Risk Management 187
Conclusion 205
Bibliography 209
About the Author 215
About the Website 217
Index 219
```

## algorithmic-trading-winning-strategies-and-their-rationale-chan-ernest-p

Titel: Algorithmic Trading: Winning Strategies and Their Rationale
Seiten im PDF: 214

```text
Preface
CHAPTER 1 Backtesting and Automated Execution 14
CHAPTER 2 The Basics of Mean Reversion 52
CHAPTER 3 Implementing Mean Reversion Strategies 76
CHAPTER 4 Mean Reversion of Stocks and ETFs 99
CHAPTER 5 Mean Reversion of Currencies and Futures 119
CHAPTER 6 Interday Momentum Strategies 144
CHAPTER 7 Intraday Momentum Strategies 166
CHAPTER 8 Risk Management 180
Conclusion 198
Bibliography 201
About the Author 206
About the Website 207
Index 208
```

## analysis-of-financial-time-series-third-edition-wiley-ruey-s

Titel: Analysis of Financial Time Series, Third Edition
Seiten im PDF: 714

```text
Preface Preface to the Second Edition Preface to the First Edition
1 Financial Time Series and Their Characteristics 28
1.1 Asset Returns 29
1.2 Distributional Properties of Returns 34
1.2.1 Review of Statistical Distributions and Their Moments 34
1.2.2 Distributions of Returns 41
1.2.3 Multivariate Returns 45
1.2.4 Likelihood Function of Returns 46
1.2.5 Empirical Properties of Returns 46
1.3 Processes Considered 49
Appendix: R Packages 51
Exercises 52
References 54
2 Linear Time Series Analysis and Its Applications 56
2.1 Stationarity 57
2.2 Correlation and Autocorrelation Function 57
2.3 White Noise and Linear Time Series 63
2.4 Simple AR Models 64
2.4.1 Properties of AR Models 65
2.4.2 Identifying AR Models in Practice 73
2.4.3 Goodness of Fit 80
2.4.4 Forecasting 81
2.5 Simple MA Models 84
2.5.1 Properties of MA Models 86
2.5.2 Identifying MA Order 87
2.5.3 Estimation 88
2.5.4 Forecasting Using MA Models 89
2.6 Simple ARMA Models 91
2.6.1 Properties of ARMA(1,1) Models 91
2.6.2 General ARMA Models 93
2.6.3 Identifying ARMA Models 93
2.6.4 Forecasting Using an ARMA Model 95
2.6.5 Three Model Representations for an ARMA Model 96
2.7 Unit-Root Nonstationarity 98
2.7.1 Random Walk 99
2.7.2 Random Walk with Drift 100
2.7.3 Trend-Stationary Time Series 102
2.7.4 General Unit-Root Nonstationary Models 102
2.7.5 Unit-Root Test 103
2.8 Seasonal Models 108
2.8.1 Seasonal Differencing 109
2.8.2 Multiplicative Seasonal Models 111
2.9 Regression Models with Time Series Errors 117
2.10 Consistent Covariance Matrix Estimation 124
2.11 Long-Memory Models 128
Appendix: Some SCA Commands 130
Exercises 131
References 134
3 Conditional Heteroscedastic Models 136
3.1 Characteristics of Volatility 137
3.2 Structure of a Model 138
3.3 Model Building 140
3.3.1 Testing for ARCH Effect 141
3.4 The ARCH Model 142
3.4.1 Properties of ARCH Models 144
3.4.2 Weaknesses of ARCH Models 146
3.4.3 Building an ARCH Model 146
3.4.4 Some Examples 150
3.5 The GARCH Model 158
3.5.1 An Illustrative Example 161
3.5.2 Forecasting Evaluation 166
3.5.3 A Two-Pass Estimation Method 167
3.6 The Integrated GARCH Model 167
3.7 The GARCH-M Model 169
3.8 The Exponential GARCH Model 170
3.8.1 Alternative Model Form 171
3.8.2 Illustrative Example 172
3.8.3 Second Example 172
3.8.4 Forecasting Using an EGARCH Model 174
3.9 The Threshold GARCH Model 176
3.10 The CHARMA Model 177
3.10.1 Effects of Explanatory Variables 179
3.11 Random Coefﬁcient Autoregressive Models 179
3.12 Stochastic Volatility Model 180
3.13 Long-Memory Stochastic Volatility Model 181
3.14 Application 182
3.15 Alternative Approaches 186
3.15.1 Use of High-Frequency Data 186
3.15.2 Use of Daily Open, High, Low, and Close Prices 189
3.16 Kurtosis of GARCH Models 192
Appendix: Some RATS Programs for Estimating Volatility Models 194
Exercises 195
References 198
4 Nonlinear Models and Their Applications 202
4.1 Nonlinear Models 204
4.1.1 Bilinear Model 204
4.1.2 Threshold Autoregressive (TAR) Model 206
4.1.3 Smooth Transition AR (STAR) Model 211
4.1.4 Markov Switching Model 213
4.1.5 Nonparametric Methods 216
4.1.6 Functional Coefﬁcient AR Model 225
4.1.7 Nonlinear Additive AR Model 225
4.1.8 Nonlinear State-Space Model 226
4.1.9 Neural Networks 226
4.2 Nonlinearity Tests 232
4.2.1 Nonparametric Tests 233
4.2.2 Parametric Tests 236
4.2.3 Applications 240
4.3 Modeling 241
4.4 Forecasting 242
4.4.1 Parametric Bootstrap 242
4.4.2 Forecasting Evaluation 242
4.5 Application 245
Appendix A: Some RATS Programs for Nonlinear Volatility Models 249
Appendix B: R and S-Plus Commands for Neural Network 250
Exercises 251
References 253
5 High-Frequency Data Analysis and Market Microstructure 258
5.1 Nonsynchronous Trading 259
5.2 Bid–Ask Spread 262
5.3 Empirical Characteristics of Transactions Data 264
5.4 Models for Price Changes 271
5.4.1 Ordered Probit Model 272
5.4.2 Decomposition Model 275
5.5 Duration Models 280
5.5.1 The ACD Model 282
5.5.2 Simulation 284
5.5.3 Estimation 287
5.6 Nonlinear Duration Models 291
5.7 Bivariate Models for Price Change and Duration 292
5.8 Application 297
Appendix A: Review of Some Probability Distributions 303
Appendix B: Hazard Function 306
Appendix C: Some RATS Programs for Duration Models 307
Exercises 309
References 311
6 Continuous-Time Models and Their Applications 314
6.1 Options 315
6.2 Some Continuous-Time Stochastic Processes 315
6.2.1 Wiener Process 316
6.2.2 Generalized Wiener Process 318
6.2.3 Ito Process 319
6.3 Ito’s Lemma 319
6.3.1 Review of Differentiation 319
6.3.2 Stochastic Differentiation 320
6.3.3 An Application 321
6.3.4 Estimation of µ and σ 322
6.4 Distributions of Stock Prices and Log Returns 324
6.5 Derivation of Black–Scholes Differential Equation 325
6.6 Black–Scholes Pricing Formulas 327
6.6.1 Risk-Neutral World 327
6.6.2 Formulas 327
6.6.3 Lower Bounds of European Options 331
6.6.4 Discussion 332
6.7 Extension of Ito’s Lemma 336
6.8 Stochastic Integral 337
6.9 Jump Diffusion Models 338
6.9.1 Option Pricing under Jump Diffusion 342
6.10 Estimation of Continuous-Time Models 345
Appendix A: Integration of Black–Scholes Formula 346
Appendix B: Approximation to Standard Normal Probability 347
Exercises 348
References 349
7 Extreme Values, Quantiles, and Value at Risk 352
7.1 Value at Risk 353
7.2 RiskMetrics 355
7.2.1 Discussion 358
7.2.2 Multiple Positions 359
7.2.3 Expected Shortfall 359
7.3 Econometric Approach to VaR Calculation 360
7.3.1 Multiple Periods 363
7.3.2 Expected Shortfall under Conditional Normality 365
7.4 Quantile Estimation 365
7.4.1 Quantile and Order Statistics 365
7.4.2 Quantile Regression 368
7.5 Extreme Value Theory 369
7.5.1 Review of Extreme Value Theory 369
7.5.2 Empirical Estimation 372
7.5.3 Application to Stock Returns 375
7.6 Extreme Value Approach to VaR 380
7.6.1 Discussion 383
7.6.2 Multiperiod VaR 384
7.6.3 Return Level 385
7.7 New Approach Based on the Extreme Value Theory 386
7.7.1 Statistical Theory 387
7.7.2 Mean Excess Function 388
7.7.3 New Approach to Modeling Extreme Values 390
7.7.4 VaR Calculation Based on the New Approach 392
7.7.5 Alternative Parameterization 394
7.7.6 Use of Explanatory Variables 398
7.7.7 Model Checking 399
7.7.8 An Illustration 400
7.8 The Extremal Index 404
7.8.1 The D(un) Condition 405
7.8.2 Estimation of the Extremal Index 408
7.8.3 Value at Risk for a Stationary Time Series 411
Exercises 411
References 414
8 Multivariate Time Series Analysis and Its Applications 416
8.1 Weak Stationarity and Cross-Correlation Matrices 417
8.1.1 Cross-Correlation Matrices 417
8.1.2 Linear Dependence 419
8.1.3 Sample Cross-Correlation Matrices 419
8.1.4 Multivariate Portmanteau Tests 424
8.2 Vector Autoregressive Models 426
8.2.1 Reduced and Structural Forms 426
8.2.2 Stationarity Condition and Moments of a VAR(1) Model 428
8.2.3 Vector AR(p) Models 430
8.2.4 Building a VAR(p) Model 432
8.2.5 Impulse Response Function 440
8.3 Vector Moving-Average Models 444
8.4 Vector ARMA Models 449
8.4.1 Marginal Models of Components 454
8.5 Unit-Root Nonstationarity and Cointegration 455
8.5.1 An Error Correction Form 458
8.6 Cointegrated VAR Models 459
8.6.1 Speciﬁcation of the Deterministic Function 461
8.6.2 Maximum-Likelihood Estimation 462
8.6.3 Cointegration Test 463
8.6.4 Forecasting of Cointegrated VAR Models 464
8.6.5 An Example 465
8.7 Threshold Cointegration and Arbitrage 469
8.7.1 Multivariate Threshold Model 471
8.7.2 The Data 472
8.7.3 Estimation 472
8.8 Pairs Trading 473
8.8.1 Theoretical Framework 473
8.8.2 Trading Strategy 475
8.8.3 Simple Illustration 476
Appendix A: Review of Vectors and Matrices 483
Appendix B: Multivariate Normal Distributions 487
Appendix C: Some SCA Commands 488
Exercises 489
References 491
9 Principal Component Analysis and Factor Models 494
9.1 A Factor Model 495
9.2 Macroeconometric Factor Models 497
9.2.1 Single-Factor Model 497
9.2.2 Multifactor Models 501
9.3 Fundamental Factor Models 503
9.3.1 BARRA Factor Model 504
9.3.2 Fama–French Approach 509
9.4 Principal Component Analysis 510
9.4.1 Theory of PCA 510
9.4.2 Empirical PCA 512
9.5 Statistical Factor Analysis 516
9.5.1 Estimation 517
9.5.2 Factor Rotation 519
9.5.3 Applications 519
9.6 Asymptotic Principal Component Analysis 525
9.6.1 Selecting the Number of Factors 526
9.6.2 An Example 527
Exercises 528
References 530
10 Multivariate Volatility Models and Their Applications 532
10.1 Exponentially Weighted Estimate 533
10.2 Some Multivariate GARCH Models 537
10.2.1 Diagonal Vectorization (VEC) Model 537
10.2.2 BEKK Model 540
10.3 Reparameterization 543
10.3.1 Use of Correlations 543
10.3.2 Cholesky Decomposition 544
10.4 GARCH Models for Bivariate Returns 548
10.4.1 Constant-Correlation Models 548
10.4.2 Time-Varying Correlation Models 552
10.4.3 Dynamic Correlation Models 558
10.5 Higher Dimensional Volatility Models 564
10.6 Factor–Volatility Models 570
10.7 Application 573
10.8 Multivariate t Distribution 575
Appendix: Some Remarks on Estimation 576
Exercises 581
References 582
11 State-Space Models and Kalman Filter 584
11.1 Local Trend Model 585
11.1.1 Statistical Inference 588
11.1.2 Kalman Filter 589
11.1.3 Properties of Forecast Error 591
11.1.4 State Smoothing 593
11.1.5 Missing Values 597
11.1.6 Effect of Initialization 598
11.1.7 Estimation 599
11.1.8 S-Plus Commands Used 599
11.2 Linear State-Space Models 603
11.3 Model Transformation 604
11.3.1 CAPM with Time-Varying Coefﬁcients 604
11.3.2 ARMA Models 607
11.3.3 Linear Regression Model 613
11.3.4 Linear Regression Models with ARMA Errors 615
11.3.5 Scalar Unobserved Component Model 617
11.4 Kalman Filter and Smoothing 618
11.4.1 Kalman Filter 618
11.4.2 State Estimation Error and Forecast Error 621
11.4.3 State Smoothing 622
11.4.4 Disturbance Smoothing 624
11.5 Missing Values 627
11.6 Forecasting 628
11.7 Application 629
Exercises 636
References 638
12 Markov Chain Monte Carlo Methods with Applications 640
12.1 Markov Chain Simulation 641
12.2 Gibbs Sampling 642
12.3 Bayesian Inference 644
12.3.1 Posterior Distributions 644
12.3.2 Conjugate Prior Distributions 645
12.4 Alternative Algorithms 649
12.4.1 Metropolis Algorithm 649
12.4.2 Metropolis–Hasting Algorithm 650
12.4.3 Griddy Gibbs 650
12.5 Linear Regression with Time Series Errors 651
12.6 Missing Values and Outliers 655
12.6.1 Missing Values 656
12.6.2 Outlier Detection 659
12.7 Stochastic Volatility Models 663
12.7.1 Estimation of Univariate Models 664
12.7.2 Multivariate Stochastic Volatility Models 670
12.8 New Approach to SV Estimation 676
12.9 Markov Switching Models 687
12.10 Forecasting 693
12.11 Other Applications 696
Exercises 697
References 698
Index 700
```

## behavioural-investing

Titel: Behavioural Investing
Seiten im PDF: 730

```text
Preface Acknowledgments
SECTION I: COMMON MISTAKES AND BASIC BIASES 25
1 Emotion, Neuroscience and Investing: Investors as Dopamine Addicts 27
Spock or McCoy? 29
The Primary of Emotion 29
Emotions: Body or Brain? 30
Emotion: Good, Bad of Both? 31
Self-Control is Like a Muscle 35
Hard-Wired for the Short Term 37
Hard-Wired to Herd 38
Plasticity as Salvation 39
2
Part Man, Part Monkey 41
The Biases We Face 43
Bias #1: I Know Better, Because I Know More 43
The Illusion of Knowledge: More Information Isn’t Better Information 44
Professionals Worse than Chance! 45
The Illusion of Control 46
Bias #2: Big̸ = Important 47
Bias #3: Show Me What I Want to See 47
Bias #4: Heads was Skill, Tails was Bad Luck 48
Bias #5: I Knew it all Along 49
Bias #6: The Irrelevant has Value as Input 49
Bias #7: I Can Make a Judgement Based on What it Looks Like 51
Bias #8: That’s Not the Way I Remember it 52
Bias #9: If you Tell Me it Is So, It Must be True 53
Bias #10: A Loss Isn’t a Loss Until I Take It 54
Conclusions 59
3 Take a Walk on the Wild Side 61
Impact Bias 63
Empathy Gaps 64
Combating the Biases 68
4 Brain Damage, Addicts and Pigeons 71
5 What Do Secretaries’ Dustbins and the Da Vinci Code have in Common? 79
6 The Limits to Learning 87
Self-Attribution Bias: Heads is Skill, Tails is Bad Luck 91
Hindsight Bias: I Knew it All Along 93
Skinner’s Pigeons 95
Illusion of Control 96
Feedback Distortion 97
Conclusions 100
SECTION II: THE PROFESSIONALS AND THE BIASES 101
7 Behaving Badly 103
The Test 105
The Results 106
Overoptimism 106
Conﬁrmatory Bias 107
Representativeness 108
The Cognitive Reﬂection Task (CRT) 109
Anchoring 111
Framing 111
Loss Aversion 113
Keynes’s beauty contest 114
Monty Hall Problem 116
Conclusions 118
SECTION III: THE SEVEN SINS OF FUND MANAGEMENT 119
8 A Behavioural Critique 121
Sin city 123
Sin 1: Forecasting (Pride) 123
Sin 2: The Illusion of Knowledge (Gluttony) 124
Sin 3: Meeting Companies (Lust) 124
Sin 4: Thinking You Can Outsmart Everyone Else (Envy) 124
Sin 5: Short Time Horizons and Overtrading (Avarice) 125
Sin 6: Believing Everything You Read (Sloth) 125
Sin 7: Group-Based Decisions (Wrath) 125
Alternative Approaches and Future Directions 126
Sin 1: Forecasting (Pride) 127
9 The Folly of Forecasting: Ignore all Economists, Strategists, & Analysts 129
Overconﬁdence as a Driver of Poor Forecasting 133
Overconﬁdence and Experts 134
Why Forecast When the Evidence Shows You Can’t? 138
Unskilled and Unaware 139
Ego Defence Mechanism 139
Why Use Forecasts? 143
Debasing 144
10 What Value Analysts? 147
Sin 2: Illusion of Knowledge (Gluttony) 155
11 The Illusion of Knowledge or Is More Information Better Information? 157
Sin 3: Meeting Companies (Lust) 165
12 Why Waste Your Time Listening to Company Management? 167
Managers are Just as Biased as the Rest of Us 169
Conﬁrmatory Bias and Biased Assimilation 172
Obedience to Authority 175
Truth or Lie? 177
Conclusions 181
Sin 4: Thinking You Can Outsmart Everyone Else (Envy) 183
13 Who’s a Pretty Boy Then? Or Beauty Contests, Rationality and Greater Fools 185
Background 187
The Game 187
The Solution 188
The Results 189
A Simple Model of Our Contest 192
Comparison with Other Experiments 194
Learning 197
Conclusions 198
Sin 5: Short Time Horizons and Overtrading (Avarice) 201
14 ADHD, Time Horizons and Underperformance 203
Sin 6: Believing Everything You Read (Sloth) 211
15 The Story is The Thing (or The Allure of Growth) 213
16 Scepticism is Rare or (Descartes vs Spinoza) 221
Cartesian Systems 223
Spinozan Systems 223
Libraries 224
A Testing Structure 224
The Empirical Evidence 224
Strategies to Counteract Na¨ıve Belief 227
Sin 7: Group Decisions (Wrath) 231
17 Are Two Heads Better Than One? 233
Beating the Biases 239
SECTION IV: INVESTMENT PROCESS AS BEHAVIOURAL DEFENCE 241
18 The Tao of Investing 243
PART A: THE BEHAVIORAL INVESTOR 247
19 Come Out of the Closet (or, Show Me the Alpha) 249
The Alpha 252
The Evolution of the Mutual Fund Industry 253
Characteristics of the Funds 255
The Average and Aggregate Active Share 255
Persistence and Performance 255
Conclusions 257
20 Strange Brew 259
The Long Run 261
Death of Indexing 262
Getting the Long Run Right 262
The Short Run 263
Tactical Asset Allocation 263
Equity Managers 264
Break the Long-Only Constraint 266
Add Breadth 268
Not Just an Excuse for Hedge Funds 269
Truly Alternative Investments 269
Conclusions 270
21 Contrarian or Conformist? 271
22 Painting by Numbers: An Ode to Quant 283
Neurosis or Psychosis? 285
Brain Damage Detection 286
University Admissions 287
Criminal Recidivism 287
Bordeaux Wine 287
Purchasing Managers 288
Meta-Analysis 288
The Good News 291
So Why Not Quant? 292
23 The Perfect Value Investor 295
Trait I: High Concentration In Portfolios 297
Trait II: They Don’t Need to Know Everything, and Don’t Get Caught in the Noise 300
Trait III: A Willingness to Hold Cash 300
Trait IV: Long Time Horizons 301
Trait V: An Acceptance of Bad Years 302
Trait VI: Prepared to Close Funds 302
24 A Blast from the Past 303
The Unheeded Words of Keynes and Graham 305
On the Separation of Speculation and Investment 305
On the Nature of Excess Volatility 306
On the Folly of Forecasting 307
On the Role of Governance and Agency Problems 308
On the Importance (and Pain) of Being a Contrarian 309
On the Flaws of Professional Investors 310
On the Limits to Arbitrage 310
On the Importance of the Long Time Horizon 311
On the Difﬁculty of Deﬁning Value 312
On the Need to Understand Price Relative to Value 312
On Why Behavioural Errors don’t Cancel Out 313
On Diversiﬁcation 313
On the Current Juncture 313
On the Margin of Safety 314
On Beta 315
On the Dangers of Overcomplicating 315
On the Use of History 315
25 Why Not Value? The Behavioural Stumbling Blocks 317
Knowledge̸ = Behaviour 319
Loss Aversion 320
Delayed Gratiﬁcation and Hard-Wiring for the Short Term 321
Social Pain and the Herding Habit 324
Poor Stories 325
Overconﬁdence 325
Fun 327
No, Honestly I Will Be Good 327
PART B: THE EMPIRICAL EVIDENCE: VALUE IN ALL ITS FORMS 329
26 Bargain Hunter (or It Offers Me Protection) 331
Written with Rui Antunes The Methodology 332
Does Value Work? 333
The Anatomy of Value 334
The Siren of Growth 335
Growth Doesn’t Mean Ignoring Valuation 335
The Disappointing Reality of Growth 337
Analyst Accuracy? 338
Value versus Growth 340
Key points 341
Regional Tables 342
Global 342
USA 344
Europe 347
Japan 349
27 Better Value (or The Dean Was Right!) 353
Written with Rui Antunes 28 The Little Note that Beats the Market 361
Written with Sebastian Lancetti The Methodology and the Data 363
The Results 364
The Little Book Works 364
Value Works 365
EBIT/EV Better than Simple PE 365
Quality Matters for Value 365
Career Defence as an Investment Strategy 366
What About the Long/Short View? 367
The Future for the Little Book 368
Tables and Figures 369
Regional Results 369
29 Improving Returns Using Inside Information 379
Patience is a Virtue 381
Using Inside Information 381
A Hedge Perspective 383
Risk or Mispricing? 383
Evidence for Behavioural Errors 384
Evidence Against the Risk View 385
European Evidence 387
Conclusions 389
30 Just a Little Patience: Part I 391
31 Just a Little Patience: Part II 399
Written with Sebastian Lancetti Value Perspective 401
Growth Perspective 404
Growth and Momentum 405
Value for Growth Investors 406
Value and Momentum 407
Implications 407
32 Sectors, Value and Momentum 411
Value 413
Momentum 413
Sectors: Value or Growth 414
Stocks or Sectors 415
33 Sector-Relative Factors Works Best 419
Written with Andrew Lapthorne Methodology 422
The Results 422
Conclusion 427
34 Cheap Countries Outperform 429
Strategy by Strategy Information 433
PART C: RISK, BUT NOT AS WE KNOW IT 447
35 CAPM is CRAP (or, The Dead Parrot Lives!) 449
A Brief History of Time 451
CAPM in Practice 451
Why Does CAPM Fail? 455
CAPM Today and Implications 456
36 Risk Managers or Risk Maniacs? 461
37 Risk: Finance’s Favourite Four-Letter Word 469
The Psychology of Risk 471
Risk in Performance Measurement 471
Risk from an Investment Perspective 472
SECTION V: BUBBLES AND BEHAVIOUR 477
38 The Anatomy of a Bubble 479
Displacement 481
Credit Creation 481
Euphoria 483
Critical Stage/Financial Distress 483
Revulsion 487
39 De-bubbling: Alpha Generation 493
Bubbles in the Laboratory 495
Bubbles in the Field 496
Displacement: The Birth of a Boom 497
Credit Creation: Nurturing the Boom 497
Euphoria 500
Critical Stage/Financial Distress 501
Revulsion 507
Applications 511
Asset Allocation 511
Alpha Generation 512
Balance Sheets 513
Earnings Quality 513
Capital Expenditure 514
Long-Only Funds 515
Summary 515
40 Running with the Devil: A Cynical Bubble 517
The Main Types of Bubble 520
Rational/Near Rational Bubbles 520
Intrinsic Bubbles 522
Fads 523
Informational Bubbles 523
Psychology of Bubbles 524
Composite Bubbles and the De-Bubbling Process 524
Experimental Evidence: Bubble Echoes 527
Market Dynamics and the Investment Dangers of Near Rational Bubbles 527
Conclusions 529
41 Bubble Echoes: The Empirical Evidence 531
Conclusions 540
SECTION VI: INVESTMENT MYTH BUSTERS 543
42 Belief Bias and the Zen Investing 545
Belief Bias and the X-System 548
Conﬁdence Isn’t a Proxy for Accuracy 552
Belief Bias and the Zen of Investing 552
43 Dividends Do Matter 553
Conclusions 564
44 Dividends, Repurchases, Earnings and the Coming Slowdown 565
45 Return of the Robber Barons 573
46 The Purgatory of Low Returns 587
47 How Important is the Cycle? 597
48 Have We Really Learnt So Little? 605
49 Some Random Musings on Alternative Assets 611
Hedge Funds 613
Commodities 614
Which Index? 614
Composition of Commodity Futures Returns 615
The Times They are A-Changin’ 615
Conclusions 619
SECTION VII: CORPORATE GOVERNANCE AND ETHICS 621
50 Abu Ghraib: Lesson from Behavioural Finance and for Corporate Governance 623
Fundamental Attribution Error 625
Zimbardo’s Prison Experiment 626
Milgram: The Man that Shocked the World 628
Conditions that Turn Good People Bad 632
Conclusions 633
51 Doing the Right Thing or the Psychology of Ethics 635
The Ethical Blindspot 637
The Origins of Moral Judgements 638
Examples of Bounded Ethicality and Unconscious Biases 641
Implicit Attitudes (Unconscious Prejudices) 641
In-Group Bias (Bias that Favours Your Own Group) 643
Overclaiming Credit (Bias that Favours You) 644
Conﬂicts of Interest (Bias that Favours Those Who Can Pay You) 645
Mechanisms Driving Poor Ethical Behaviour 651
Language Euphemisms 652
Slippery Slope 652
Errors in Perceptual Causation 652
Constraints Induced by Representations of the Self 653
Combating Unethical Behaviour 653
52 Unintended Consequences and Choking under Pressure: The Psychology of Incentives 655
Evidence from the Laboratory 659
Evidence from the Field 662
Child Care Centres 662
Blood Donations 662
Football Penalty Kicks 663
Basketball Players 664
Back to the Laboratory 664
Who is Likely to Crack Under Pressure? 665
Conclusions 667
SECTION VIII: HAPPINESS 669
53 If It Makes You Happy 671
Top 10 677
54 Materialism and the Pursuit of Happiness 679
Aspiration Index 681
Materialism and Happiness: The Evidence 682
Problems of Materialism 684
What to Do? 684
Why Experiences Over Possessions? 687
Conclusions 689
References 691
Index 701
```

## cycle-analytics-for-traders-advanced-technical-trading-ehlers-john-f

Titel: Cycle Analytics for Traders: Advanced Technical Trading Concepts
Seiten im PDF: 239

```text
Preface
About the Author
CHAPTER 1 Unified Filter Theory 12
Transfer Response 12
Nonrecursive Filters 14
Recursive Filters 19
Generalized Filters 21
Programming the Filters 22
Wave Amplitude, Power, and Decibels (dB) 24
Key Points to Remember 24
CHAPTER 2 SMAs, EMAs, or Other? 26
Simple Moving Averages (SMAs) 26
Exponential Moving Averages (EMAs) 29
Weighted Moving Averages (WMAs) 32
Median Filter 33
Key Points to Remember 34
CHAPTER 3 Smoothing Filters on Steroids 35
Nonrecursive Filters 35
Modified Simple Moving Averages 39
Modified Least-Squares Quadratics 40
SuperSmoother 41
SuperSmoother Filter Applications 44
Key Points to Remember 46
CHAPTER 4 Decyclers 48
Decycler Construction 48
Decycler Application 50
Decycler Oscillator 52
Key Points to Remember 54
CHAPTER 5 Band-Pass Filters 55
Band-Pass Filter 55
Band-Pass Filter Q 59
Automatic Gain Control (AGC) 62
Spectral Dilation Removal 64
Band-Pass Filter 64
Measuring the Cycle Period 66
Key Points to Remember 69
CHAPTER 6 Market Structure and the Hurst Coefficient 71
Fractal Dimension 73
Computing the Hurst Coefficient 75
The Hurst Coefficient in Action 76
Drunkard’s Walk Hypothesis for Market Structure 78
Key Points to Remember 82
CHAPTER 7 Spectral Dilation 84
Frequency Content of Indicator Outputs 84
Roofing Filter as an Indicator 87
Impact of Spectral Dilation on Conventional Indicators 90
Key Points to Remember 95
CHAPTER 8 Autocorrelation 97
Background 97
Autocorrelation 99
Autocorrelation Periodogram 108
Autocorrelation Reversals 116
Key Points to Remember 119
CHAPTER 9 FourierTransforms T 121
Spectral Dilation 122
Discrete Fourier Transform (DFT) 123
Key Points to Remember 130
CHAPTER 10 Comb Filter Spectral Estimates 131
Spectral Dilation 131
Computing a Comb Filter Spectral Estimate 132
Key Points to Remember 139
CHAPTER 11 Adaptive Filters 140
Adaptive Relative Strength Index (RSI) 140
Adaptive Stochastic Indicator 147
Adaptive CCI (Commodity Channel Index) 152
Adaptive Band-Pass Filter 157
Adaptive Indicator Comparison 162
Key Points to Remember 163
CHAPTER 12 The Even Better Sinewave Indicator 164
Even Better Sinewave Approach 165
Even Better Sinewave Description 165
Using the Even Better Sinewave Indicator 167
Key Points to Remember 169
CHAPTER 13 Convolution 170
Theoretical Foundation 170
Heat Map Display 173
Computing Convolution 174
Key Points to Remember 179
CHAPTER 14 The HilbertTransformer T 180
Analytic Signals 181
Hilbert Transformer Mathematics 182
Computing the Hilbert Transformer 186
The Hilbert Transformer Indicator 188
Using the Hilbert Transformer to Compute the Dominant Cycle 191
Dual Differentiator 192
Phase Accumulation 194
Homodyne 197
Key Points to Remember 199
CHAPTER 15 IndicatorTransforms T 200
Fisher Transform 200
Inverse Fisher Transform 203
Cube Transform 205
Key Points to Remember 207
CHAPTER 16 SwamiCharts 208
SwamiCharts Overview 209
SwamiCharts RSI 210
SwamiCharts Stochastic 215
Roll Your Own SwamiCharts 221
Key Points to Remember 221
CHAPTER 17 Swing-Trading T Strategies 222
Conventional Wisdom 224
Anticipating the Turning Point 225
Sine Wave Uniqueness 226
Safety Valve 229
Exiting a Trade 230
Stop Loss 230
Evaluating a Trading Strategy 231
Monte Carlo Evaluation 232
Stockspotter.com 233
Key Points to Remember 234
About the Website 236
Index 237
```

## dual-momentum-investing

Titel: Dual Momentum Investing
Seiten im PDF: 236

```text
FOREWORD by Wesley R. Gray, PhD
ACKNOWLEDGMENTS
PREFACE
CHAPTER 1 WORLD’S FIRST INDEX FUND 16
CHAPTER 2 WHAT GOES UP … STAYS UP 25
CHAPTER 3 MODERN PORTFOLIO THEORY PRINCIPLES AND PRACTICES 35
CHAPTER 4 RATIONAL AND NOT-SO-RATIONAL EXPLANATIONS OF MOMENTUM 44
CHAPTER 5 ASSET SELECTION: THE GOOD, THE BAD, AND THE UGLY 52
CHAPTER 6 SMART BETA AND OTHER URBAN LEGENDS 76
CHAPTER 7 MEASURING AND MANAGING RISK 88
CHAPTER 8 GLOBAL EQUITIES MOMENTUM 96
CHAPTER 9 MO’ BETTER MOMENTUM 123
CHAPTER 10 FINAL THOUGHTS 140
APPENDIX A GLOBAL EQUITY MOMENTUM MONTHLY RESULTS 146
APPENDIX B ABSOLUTE MOMENTUM: A SIMPLE RULE-BASED STRATEGY AND UNIVERSAL TREND-FOLLOWING OVERLAY
NOTES
GLOSSARY
BIBLIOGRAPHY
RECOMMENDED READING 213
INDEX
```

## elliott-wave-principle

Titel: Elliott Wave Principle: Key to Market Behavior
Seiten im PDF: 138

```text
A Capsule Summary of the Wave Principle 1
Glossary
Lesson 1: Introduction to the Wave Principle 8
Lesson 2: Details of the Complete Cycle 11
Lesson 3: Essential Concepts 13
Lesson 4: Motive Waves 17
Lesson 5: Diagonal Triangles 22
Lesson 6: Zigzags 26
Lesson 7: Flats (3-3-5) 29
Lesson 8: Triangles 32
Lesson 9: Corrective Combinations 35
Lesson 10: The guideline of alternation 38
Lesson 11: Forecasting corrective waves 41
Lesson 12: Channeling 44
Lesson 13: More Guidelines 48
Lesson 14: Wave Personality 51
Lesson 15: Practical Application 55
Lesson 16: Introducing Fibonacci 60
Lesson 17: FIBONACCI GEOMETRY 66
Lesson 18: The Meaning Of Phi 74
Lesson 19: PHI AND THE STOCK MARKET 77
Lesson 20: INTRODUCTION TO RATIO ANALYSIS 82
Lesson 21: Motive and Corrective Wave Multiples 84
Lesson 22: APPLIED RATIO ANALYSIS 87
Lesson 23: MULTIPLE WAVE RELATIONSHIPS 90
Lesson 24: A REAL-TIME APPLICATION OF MULTIPLE WAVE RELATIONSHIPS 92
Lesson 25: FIBONACCI TIME SEQUENCES 97
Lesson 26: LONG TERM WAVES 103
Lesson 27: THE WAVE PATTERN UP TO 1978 106
Lesson 28: Individual Stocks 111
Lesson 29: Commodities 115
Lesson 30: DOW THEORY, CYCLES, NEWS AND RANDOM WALK 120
Lesson 31: TECHNICAL AND ECONOMIC ANALYSIS 124
Lesson 32: A FORECAST FROM 1982, PART I 128
Lesson 33: A FORECAST FROM 1982, PART II 131
Lesson 34: Nearing the Pinnacle of a Grand Supercycle 135
```

## evidence-based-technical-analysis

Titel: Evidence-Based Technical Analysis
Seiten im PDF: 523

```text
Acknowledgments About the Author Introduction 5
PART I Methodological, Psychological, Philosophical, and Statistical Foundations
CHAPTER 1 Objective Rules and Their Evaluation 18
CHAPTER 2 The Illusory Validity of Subjective Technical Analysis 34
CHAPTER 3 The Scientiﬁc Method and Technical Analysis 104
CHAPTER 4 Statistical Analysis 164
CHAPTER 5 Hypothesis Tests and Conﬁdence Intervals 216
CHAPTER 6 Data-Mining Bias: The Fool’s Gold of Objective TA 253
CHAPTER 7 Theories of Nonrandom Price Motion 329
PART II Case Study: Signal Rules for the S&P 500 Index
CHAPTER 8 Case Study of Rule Data Mining for the S&P 500 385
CHAPTER 9 Case Study Results and the Future of TA 437
APPENDIX Proof That Detrending Is Equivalent to Benchmarking Based on Position Bias 471
Notes 472
Index 512
```

## expectations-investing

Titel: Expectations Investing
Seiten im PDF: 262

```text
Foreword
Preface
Acknowledgments
1 The Case for Expectations Investing 19
PART I Gathering the Tools
2 How the Market Values Stocks 37
3 The Expectations Infrastructure 60
4 Analyzing Competitive Strategy 73
PART II Implementing the Process
5 How to Estimate Price-Implied Expectations 101
6 Identifying Expectations Opportunities 111
7 Buy, Sell, or Hold? 132
8 Beyond Discounted Cash Flow 146
9 Across the Economic Landscape 166
PART III Reading Corporate Signals and Sources of Opportunities
10 Mergers and Acquisitions 183
11 Share Buybacks 202
12 Sources of Expectations Opportunities 219
Notes 233
Index 253
```

## financial-statement-analysis-and-security-valuation-5e-stephen-h

Titel: Financial Statement Analysis and Security Valuation, Fifth Edition
Seiten im PDF: 769

```text
List of Cases List of Accounting Clinics
Chapter 1 Introduction to Investing and Valuation 29
Investment Styles and Fundamental Analysis 30
Bubble, Bubble, Toil, and Trouble 33
How Bubbles Work 34
Analysts During the Bubble 35
More Toil and Trouble 35
Fundamental Analysis Anchors Investors 36
The Setting: Investors, Firms, Securities, and Capital Markets 37
The Business of Analysis: The Professional Analyst 39
Investing in Firms: The Outside Analyst 39
Investing Within Firms: The Inside Analyst 40
The Analysis of Business 41
Strategy and Valuation 42
Mastering the Details 43
The Key Question: Sustainability of Competitive Advantage 44
Financial Statements: The Lens on the Business 44
Choosing a Valuation Technology 45
Guiding Principles 45
Anchoring Value on the Financial Statements 47
How to Use This Book 48
An Outline of the Book 48
The Web Connection 49
Key Concepts 49
A Continuing Case: Kimberly-Clark Corporation 51
Concept Questions 54
Exercises 55
Minicase 57
Chapter 2 Introduction to the Financial Statements 59
The Analyst’s Checklist 60
The Form of the Financial Statements 61
Introducing Nike, Inc. 61
The Balance Sheet 61
The Income Statement 63
The Cash Flow Statement 67
The Statement of Shareholders’Equity 67
The Footnotes and Supplementary Information to Financial Statements 68
The Articulation of the Financial Statements: How the Statements Tell a Story 69
Measurement in the Financial Statements 71
The Price-to-Book Ratio 71
Measurement in the Balance Sheet 73
Measurement in the Income Statement 73
The Price-Earnings Ratio 77
Accounting as an Anchor: Don’t Mix What You Know with Speculation 78
Tension in Accounting 80
Accounting Quality 81
Summary 82
The Web Connection 82
Key Concepts 83
The Analyst’s Toolkit 84
A Continuing Case: Kimberly-Clark Corporation 84
Concept Questions 90
Exercises 90
Minicase 96
PART ONE FINANCIAL STATEMENTS AND VALUATION 99
Chapter 3 How Financial Statements Are Used in Valuation 101
The Analyst’s Checklist 102
Multiple Analysis 103
The Method of Comparables 103
Screening on Multiples 106
Asset-Based Valuation 109
Fundamental Analysis 111
The Process of Fundamental Analysis 112
Financial Statement Analysis, Pro Forma Analysis, and Fundamental Analysis 113
The Architecture of Fundamental Analysis: The Valuation Model 114
Terminal Investments and Going-Concern Investments 115
Valuation Models for Terminal Investments 116
Valuation Models for Going-Concern Investments 118
Criteria for a Practical Valuation Model 118
What Generates Value? 119
Valuation Models, the Required Return, and Asset Pricing Models 123
Summary 124
The Web Connection 124
Key Concepts 125
The Analyst’s Toolkit 126
A Continuing Case: Kimberly-Clark Corporation 126
Concept Questions 127
Exercises 128
Minicases 131
Appendix The Required Return and Asset Pricing Models 133
Chapter 4 Cash Accounting,Accrual Accounting, and Discounted Cash Flow Valuation 137
The Analyst’s Checklist 138
The Dividend Discount Model 138
The Discounted Cash Flow Model 141
Free Cash Flow and Value Added 144
The Statement of Cash Flows 146
The Cash Flow Statement under IFRS 149
Forecasting Free Cash Flows 150
Cash Flow, Earnings, and Accrual Accounting 151
Earnings and Cash Flows 151
Accruals, Investments, and the Balance Sheet 154
Summary 156
The Web Connection 156
Key Concepts 157
The Analyst’s Toolkit 157
A Continuing Case: Kimberly-Clark Corporation 158
Concept Questions 158
Exercises 159
Minicase 165
Chapter 5 Accrual Accounting and Valuation: Pricing Book Values 167
The Analyst’s Checklist 168
The Concept Behind the Price-to-Book Ratio 168
Beware of Paying Too Much for Earnings 168
Prototype Valuations 169
Valuing a Project 169
Valuing a Savings Account 170
The Normal Price-to-Book Ratio 171
A Model for Anchoring Value on Book Value 172
Residual Earnings Drivers and Value Creation 174
A Simple Demonstration and a Simple Valuation Model 177
Applying the Model to Equities 178
The Forecast Horizon and the Continuing Value Calculation 179
Beware of Paying Too Much for Growth 182
Converting Analysts’Forecasts to a Valuation 183
Build Your Own Valuation Engine 184
Applying the Model to Projects and Strategies 186
Features of the Residual Earnings Valuation 188
Book Value Captures Value and Residual Earnings Captures Value Added to Book Value 188
Protection from Paying Too Much for Earnings Generated by Investment 189
Protection from Paying Too Much for Earnings Created by the Accounting 190
Capturing Value Not on the Balance Sheet—for All Accounting Methods 191
Residual Earnings Are Not Affected by Dividends, Share Issues, or Share Repurchases 192
What the Residual Earnings Model Misses 192
The Web Connection 192
Summary 192
Key Concepts 193
The Analyst’s Toolkit 193
A Continuing Case: Kimberly-Clark Corporation 194
Concept Questions 194
Exercises 195
Minicases 200
Chapter 6 Accrual Accounting and Valuation: Pricing Earnings 205
The Analyst’s Checklist 206
The Concept Behind the Price-Earnings Ratio 206
Beware of Paying Too Much for Earnings Growth 207
From Price-to-Book Valuation to P/E Valuation 207
Prototype Valuation 208
The Normal Forward P/E Ratio 210
The Normal Trailing P/E Ratio 211
A Poor P/E Model 212
A Model for Anchoring Value on Earnings 212
Measuring Abnormal Earnings Growth 214
A Simple Demonstration and a Simple Valuation Model 215
Anchoring Valuation on Current Earnings 216
Applying the Model to Equities 217
Converting Analysts’Forecasts to a Valuation 218
Build Your Own Valuation Engine 219
Features of the Abnormal Earnings Growth Model 221
Buy Earnings 222
Abnormal Earnings Growth Valuation and Residual Earnings Valuation 222
Abnormal Earnings Growth Is Not Affected by Dividends, Share Issues, or Share Repurchases 223
Accounting Methods and Valuation 223
The Fed Model 224
PEG Ratios 226
Summary 227
The Web Connection 228
Key Concepts 228
The Analyst’s Toolkit 228
A Continuing Case: Kimberly-Clark Corporation 229
Concept Questions 229
Exercises 230
Minicase 235
Chapter 7 Valuation and Active Investing 237
The Analyst’s Checklist 238
How the Fundamental Investor Operates 238
Common Misconceptions About Valuation 238
Applying Fundamental Principles 240
Challenging Speculation in the Market Price 240
Reverse Engineering the S&P 500 242
Challenging the Price of a Stock 245
Reverse Engineering with the Abnormal Earnings Growth Model 248
Build Your Own Active Investing Tool 249
The Web Connection 249
Summary 249
Key Concepts 250
The Analyst’s Toolkit 250
A Continuing Case: Kimberly-Clark Corporation 250
Concept Questions 251
Exercises 252
Minicases 256
PART TWO THE ANALYSIS OF FINANCIAL STATEMENTS 259
Chapter 8 Viewing the Business Through the Financial Statements 261
The Analyst’s Checklist 262
Business Activities: The Cash Flows 263
The Reformulated Cash Flow Statement 267
The Reformulated Balance Sheet 268
Business Activities: All Stocks and Flows 269
The Reformulated Income Statement 270
Accounting Relations That Govern Reformulated Statements 270
The Sources of Free Cash Flow and the Disposition of Free Cash Flow 271
The Drivers of Dividends 271
The Drivers of Net Operating Assets and Net Indebtedness 272
Tying It Together for Shareholders: What Generates Value? 273
Build Your Own Analysis Engine 275
Summary 277
The Web Connection 277
Key Concepts 278
The Analyst’s Toolkit 278
A Continuing Case: Kimberly-Clark Corporation 279
Concept Questions 279
Exercises 280
Chapter 9 The Analysis of the Statement of Shareholders’ Equity 285
The Analyst’s Checklist 286
Reformulating the Statement of Owners’ Equity 286
Running with Nike 287
Reformulation Procedures 287
Dirty-Surplus Accounting 290
Comprehensive Income Reporting Under U.S. GAAP and IFRS 292
Ratio Analysis 293
Payout and Retention Ratios 293
Shareholder Proﬁtability 294
Growth Ratios 294
Hidden Dirty Surplus 295
Issue of Shares in Operations 295
Issue of Shares in Financing Activities 299
Handling Diluted Earnings per Share 299
Share Transactions in Inefﬁcient Markets 301
The Eye of the Shareholder 302
Build Your Own Analysis Engine 303
Accounting Quality Watch 303
The Web Connection 305
Summary 305
Key Concepts 305
The Analyst’s Toolkit 306
A Continuing Case: Kimberly-Clark Corporation 307
Concept Questions 308
Exercises 309
Minicase 315
Chapter 10 The Analysis of the Balance Sheet and Income Statement 319
The Analyst’s Checklist 320
Reformulation of the Balance Sheet 320
Issues in Reformulating Balance Sheets 321
Strategic Balance Sheets 328
Reformulation of the Income Statement 330
Tax Allocation 331
Issues in Reformulating Income Statements 335
Value Added to Strategic Balance Sheets 339
Residual Income from Operations 339
Comparative Analysis of the Balance Sheet and Income Statement 341
Common-Size Analysis 342
Trend Analysis 343
Ratio Analysis 345
Build Your Own Analysis Engine 348
Summary 348
The Web Connection 349
Key Concepts 349
The Analyst’s Toolkit 350
A Continuing Case: Kimberly-Clark Corporation 351
Concept Questions 352
Exercises 352
Minicases 361
Chapter 11 The Analysis of the Cash Flow Statement 369
The Analyst’s Checklist 370
The Calculation of Free Cash Flow 370
GAAP Statement of Cash Flows and Reformulated Cash Flow Statements 372
Reclassifying Cash Transactions 373
Tying It Together 378
Cash Flow from Operations 380
Summary 382
The Web Connection 382
Key Concepts 383
The Analyst’s Toolkit 383
A Continuing Case: Kimberly-Clark Corporation 383
Concept Questions 384
Exercises 384
Minicase 389
Chapter 12 The Analysis of Proﬁtability 391
The Analyst’s Checklist 392
The Analysis of Return on Common Equity 392
First-Level Breakdown: Distinguishing Financing and Operating Activities and the Effect of Leverage 393
Financial Leverage 393
Operating Liability Leverage 395
Summing Financial Leverage and Operating Liability Leverage Effects on Shareholder Proﬁtability 397
Return on Net Operating Assets and Return on Assets 398
Financial Leverage and Debt-to-Equity Ratios 400
Second-Level Breakdown: Drivers of Operating Proﬁtability 400
Third-Level Breakdown 403
Proﬁt Margin Drivers 403
Turnover Drivers 403
Key Drivers 406
Borrowing Cost Drivers 407
Build You Own Analysis Engine 408
The Web Connection 409
Summary 409
Key Concepts 409
The Analyst’s Toolkit 410
A Continuing Case: Kimberly-Clark Corporation 410
Concept Questions 411
Exercises 412
Minicase 418
Chapter 13 The Analysis of Growth and Sustainable Earnings 419
The Analyst’s Checklist 420
What Is Growth? 420
Warnings About Growth 421
Cutting to the Core: Sustainable Earnings 423
Core Operating Income 423
Issues in Identifying Core Operating Income 424
Core Operating Proﬁtability 431
Core Borrowing Cost 433
Analysis of Growth 434
Growth Through Proﬁtability 434
Operating Leverage 435
Analysis of Changes in Financing 436
Analysis of Growth in Shareholders’Equity 436
Growth, Sustainable Earnings, and the Evaluation of P/B Ratios and P/E Ratios 438
How Price-to-Book Ratios and Trailing P/E Ratios Articulate 438
Trailing Price-Earnings Ratios and Transitory Earnings 441
P/E Ratios and the Analysis of Sustainable Earnings 443
Price-to-Book and Growth 443
Summary 444
The Web Connection 444
Key Concepts 445
The Analyst’s Toolkit 446
A Continuing Case: Kimberly-Clark Corporation 446
Concept Questions 447
Exercises 448
Minicases 452
PART THREE FORECASTING AND VALUATION ANALYSIS 461
Chapter 14 The Value of Operations and the Evaluation of Enterprise Price-to-Book Ratios and Price-Earnings Ratios 463
The Analyst’s Checklist 464
A Modiﬁcation to Residual Earnings Forecasting: Residual Operating Income 465
The Drivers of Residual Operating Income 468
A Modiﬁcation to Abnormal Earnings Growth Forecasting: Abnormal Growth in Operating Income 470
Abnormal Growth in Operating Income and the “Dividend” from Operating Activities 470
Eye on the Future: Sustainable Income 472
The Cost of Capital and Valuation 472
The Cost of Capital for Operations 473
The Cost of Capital for Debt 474
Operating Risk, Financing Risk, and the Cost of Equity Capital 475
Financing Risk and Return and the Valuation of Equity 477
Leverage and Residual Earnings Valuation 477
Leverage and Abnormal Earnings Growth Valuation 478
Leverage Creates Earnings Growth 483
Debt and Taxes 486
Mark-to-Market Accounting: A Tool for Incorporating the Liability for Stock Options in Valuation 488
Enterprise Multiples 490
Enterprise Price-to-Book Ratios 490
Enterprise Price-Earnings Ratios 492
Summary 495
The Web Connection 495
Key Concepts 496
The Analyst’s Toolkit 496
A Continuing Case: Kimberly-Clark Corporation 497
Concept Questions 498
Exercises 499
Minicase 504
Chapter 15 Anchoring on the Financial Statements: Simple Forecasting and Simple Valuation 507
The Analyst’s Checklist 508
Simple Forecasts and Simple Valuations 509
Introducing PPE, Inc. 509
The No-Growth Forecast and Valuation 510
The Growth Forecast and Valuation 511
Simple Forecasting: Adding information to Financial Statement Information 515
Weighed-Average Forecasts of Growth 515
Simple Valuations with Short-Term and Long-Term Growth Rates 515
Growth in Sales as a Simple Forecast of Growth 516
Information in Analysts’Forecasts 517
Simple Valuation as an Analysis Tool 518
Sensitivity Analysis 518
Reverse Engineering to Challenge the Market Price 518
Summary 519
The Web Connection 520
Key Concepts 520
The Analyst’s Toolkit 520
A Continuing Case: Kimberly-Clark Corporation 521
Concept Questions 521
Exercises 521
Minicases 527
Chapter 16 Full-Information Forecasting,Valuation, and Business Strategy Analysis 531
The Analyst’s Checklist 532
Financial Statement Analysis: Focusing the Lens on the Business 532
1. Focus on Residual Operating Income and Its Drivers 533
2. Focus on Change 534
3. Focus on Key Drivers 541
4. Focus on Choices Versus Conditions 542
Full-Information Forecasting and Pro Forma Analysis 542
A Forecasting Template 547
Features of Accounting-Based Valuation 552
Value Generated in Share Transactions 553
Mergers and Acquisitions 554
Share Repurchases and Buyouts 555
Financial Statement Indicators and Red Flags 555
Business Strategy Analysis and Pro Forma Analysis 557
Unarticulated Strategy 557
Scenario Analysis 558
The Web Connection 559
Summary 559
Key Concepts 560
The Analyst’s Toolkit 560
A Continuing Case: Kimberly-Clark Corporation 561
Concept Questions 561
Exercises 562
Minicases 569
PART FOUR ACCOUNTING ANALYSIS AND VALUATION 579
Chapter 17 Creating Accounting Value and Economic Value 581
The Analyst’s Checklist 582
Value Creation and the Creation of Residual Earnings 582
Accounting Methods, Price-to-Book Ratios, Price-Earnings Ratios, and the Valuation of Going Concerns 585
Accounting Methods with a Constant Level of Investment 585
Accounting Methods with a Changing Level of Investment 588
An Exception: LIFO Accounting 592
Hidden Reserves and the Creation of Earnings 593
Conservative and Liberal Accounting in Practice 597
LIFO Versus FIFO 598
Research and Development in the Pharmaceuticals Industry 599
Expensing Goodwill and Research and Development Expenditures 600
Liberal Accounting: Breweries and Hotels 601
Proﬁtability in the 1990s 601
Economic-Value-Added Measures 602
Accounting Methods and the Forecast Horizon 602
The Quality of Cash Accounting and Discounted Cash Flow Analysis 603
Growth, Risk, and Valuation 604
Summary 605
The Web Connection 606
Key Concepts 606
The Analyst’s Toolkit 607
Concept Questions 607
Exercises 608
Minicase 613
Chapter 18 Analysis of the Quality of Financial Statements 617
The Analyst’s Checklist 618
What Is Accounting Quality? 618
Accounting Quality Watch 619
Five Questions About Accounting Quality 620
Cutting Through the Accounting: Detecting Income Shifting 621
Separating What We Know from Speculation 624
Prelude to a Quality Analysis 625
Quality Diagnostics 627
Diagnostics to Detect Manipulated Sales 630
Diagnostics to Detect Manipulation of Core Expenses 631
Diagnostics to Detect Manipulation of Unusual Items 639
Detecting Transaction Manipulation 641
Core Revenue Timing 641
Core Revenue Structuring 641
Core Expense Timing 642
Releasing Hidden Reserves 642
Other Core Income Timing 643
Unusual Income Timing 643
Organizational Manipulation: Off-Balance- Sheet Operations 643
Justiﬁable Manipulation? 644
Disclosure Quality 644
Quality Scoring 645
Abnormal Returns to Quality Analysis 647
Summary 648
The Web Connection 648
Key Concepts 648
The Analyst’s Toolkit 649
Concept Questions 650
Exercises 651
Minicases 660
PART FIVE THE ANALYSIS OF RISK AND RETURN 667
Chapter 19 The Analysis of Equity Risk and Return for Active Investing 669
The Analyst’s Checklist 670
The Required Return and the Expected Return 670
The Nature of Risk 671
The Distribution of Returns 671
Diversiﬁcation and Risk 675
Asset Pricing Models 676
Fundamental Risk 678
Risk to the Return on Common Equity 680
Growth Risk 681
Value-at-Risk Proﬁling 681
Adaptation Options and Growth Options 686
Strategy and Risk 687
Discounting for Risk 687
Price Risk 688
Market Inefﬁciency Risk 688
Liquidity Risk 691
Inferring Expected Returns for Active Investing 691
Growth-Return Proﬁles 693
Finessing the Required Return Problem 694
Evaluating Implied Expected Returns with Value-at-Risk Proﬁles 694
Investing Within Risk Classes 695
Beware of Paying for Risky Growth 695
Expected Returns in Uncertain Times 697
Summary 697
The Web Connection 698
Key Concepts 698
The Analyst’s Toolkit 699
Concept Questions 699
Exercises 699
Minicase 705
Chapter 20 The Analysis of Credit Risk and Return 707
The Analyst’s Checklist 708
The Suppliers of Credit 708
Financial Statement Analysis for Credit Evaluation 709
Reformulated Financial Statements 709
Short-Term Liquidity Ratios 711
Long-Term Solvency Ratios 713
Operating Ratios 714
Forecasting and Credit Analysis 714
Prelude to Forecasting: The Interpretive Background 714
Ratio Analysis and Credit-Scoring 715
Full-Information Forecasting 719
Required Return, Expected Return, and Active Debt Investing 722
Active Bond Investing 723
Liquidity Planning and Financial Strategy 723
The Web Connection 724
Summary 724
Key Concepts 725
The Analyst’s Toolkit 725
Concept Questions 726
Exercises 726
Minicase 731
Appendix A Summary of Formulas 736
Index 752
```

## global-macro-trading-profiting-in-a-new-world-economy

Titel: Global Macro Trading: Profiting in a New World Economy
Seiten im PDF: 354

```text
Preface
PART ONE: AN OVERVIEW OF GLOBAL MACRO
CHAPTER 1 Surveying the Global Macro Landscape 17
Types of Global Macro Strategies 17
Return Profile and Allocations 20
Hedge Funds and Global Macro 21
Summary 24
CHAPTER 2 Trading Process, Sizing Trades, and Monitoring Performance 25
Maintaining a Stringent Process 26
Objectivity and Bias 26
Taking Losses 29
Position Sizing 30
Unit Size 31
Volatility Adjusting Position Size 31
Risk/Reward 32
Correlation 33
Gap Risk 34
Position Sizing Sheet 35
Thematic Trade 35
Sharpe Ratio 36
Sortino Ratio 37
Drawdowns 37
Value at Risk (VaR) 37
Risk Utilization 38
Stress-Testing 40
Monitoring Performance 41
Trend Analysis 43
Bloomberg Shortcuts 45
Summary 45
CHAPTER 3 Back-Tests, Queries, and Analogs 46
Simple Back-Tests and Queries 46
An Example of Building a Query 47
Historical Correlations and Analogs 53
Summary 56
CHAPTER 4 The Building Blocks of Global Macro Trading: The Importance of Equities, Fixed Income, Foreign Exchange, and Commodities in Global Macro 57
The Four Product Groups 57
Assessing the Relationships between Assets 62
Summary 65
CHAPTER 5 Technical Analysis 66
Strengths and Weaknesses of Technical Analysis 66
Types of Charts 67
Volume and Open Interest 74
CFTC Positioning 75
Trend 77
Moving Averages 77
Bollinger Bands 78
Reversal Patterns 78
Head and Shoulders 79
Trend Lines 80
Triple Tops and Bottoms 80
Continuation Patterns 81
Triangles 81
Oscillators 82
Elliott Wave Theory 85
Parabolics 91
Seasonals 93
Cycles 94
Crowd Psychology and Contrarian Views 95
Chartered Market Technician (CMT) 98
Bloomberg Shortcuts 99
Summary 100
CHAPTER 6 Systematic Trading 101
A Brief Definition of Systematic Trading 101
Framework for Constructing a Systematic Model 102
Assets or Product Groups 102
Strategies 103
Factors 107
Risk Factors 108
Risk Premia 109
Risk Parity 110
Summary 113
PART TWO: GLOBAL MACRO TRADING FOUNDATION
CHAPTER 7 Foreign Exchange in Global Macro 116
The Role of the U.S. Dollar 116
Trading Currencies 118
Currency Regimes 120
Valuation Techniques for Foreign Exchange 129
Bloomberg Shortcuts 143
Summary 144
CHAPTER 8 Equities 145
Equity Indices Overview 145
Equity Derivatives 148
Valuation Techniques for Equities 157
Bloomberg Shortcuts 167
Summary 169
CHAPTER 9 Fixed Income 170
Funding/Money Markets 170
London Interbank Offered Rate (LIBOR) 177
Interest Rate Swaps 179
Federal (Fed) Funds 179
Overnight Indexed Swaps (OIS) 180
Forward Rate Agreements (FRAs) 183
U.S. Fixed Income Futures 184
Sovereign Credit 187
Sovereign Curve 188
Curve Inversion 188
Credit Default Swaps (CDS) 189
Exchange Traded Funds (ETFs) 194
Bloomberg Shortcuts 195
Summary 201
CHAPTER 10 Commodities 202
Supply Drivers 203
Demand Drivers 204
Ending Stock 205
Contango and Backwardation 205
CRB Index 207
Return and Volatility 207
Energy 208
Natural Gas 226
Precious Metals 230
Industrial Metals 238
Agriculture 244
Bloomberg Shortcuts 271
Summary 274
CHAPTER 11 The Role of Central Banks in Global Macro 275
Monetary Policy Goals 275
Tools Used by Central Banks 277
The Impossible Trinity 281
Monetary Base 282
Money Supply 282
Reserves 283
Zero Lower Bound and the Liquidity Trap 285
Quantitative Easing 285
Interpreting Central Bank Communication 288
Central Banks 292
Bloomberg Shortcuts 316
Summary 317
Appendix: Fed Programs during the Financial Crisis 317
CHAPTER 12 Economic Data Releases and Demographics 321
Measuring Growth 321
Inflation 322
Employment and Population 323
Balance of Payments 326
Government Indicators 329
Consumption Indicators 331
Industry and Services Indicators 332
Demographics 335
Bloomberg Shortcuts 339
Summary 340
References 341
About the Author 346
Index 347
```

## high-probability-trading-strategies

Titel: High Probability Trading Strategies
Seiten im PDF: 290

```text
Foreword Preface
PART ONE High Probability Trading Strategies for Any Market and Any Time Frame 15
CHAPTER 1 High Probability Trade Strategies for Any Market and Any Time Frame 17
Any Market, Any Time Frame 18
Conditions with a High Probability Outcome 18
Leading and Lagging Indicators 19
What You Will Learn in This Book and CD 20
Let’s Get Started 22
CHAPTER 2 Multiple Time Frame Momentum Strategy 23
What Is Momentum? 25
Multiple Time Frame Momentum Strategies 26
The Basic Dual Time Frame Momentum Strategy 26
Momentum Reversals 28
Most Price Indicators Represent Rate-of-Change 29
Momentum and Price Trends Often Diverge 30
How Dual Time Frame Momentum Strategies Work 33
Which Indicators to Use for Multiple Time Frame Momentum Strategies 45
What Are the Best Indicator Settings to Use? 50
Dual Time Frame Momentum Strategy Rules 57
Dual Time Frame Momentum Strategy Trade Filter 60
CHAPTER 3 Practical Pattern Recognition for Trends and Corrections 63
Why Is It Important to Identify a Trend or Correction? 64
Simple Pattern Recognition Based On Elliott Wave 66
Trend or Correction: The Overlap Guideline 66
ABC and Away We Go 72
Complex Corrections 78
Overlap Is the Key to Identify a Correction 80
Trends and Five-Wave Patterns 81
Greater in Time and Price 89
Fifth Waves Are the Key 91
Momentum and Pattern Position 93
Momentum and Pattern Not Enough 96
CHAPTER 4 Beyond Fib Retracements 97
Internal Retracements and Corrections 98
Alternate Price Projections Qualify Internal Retracements 103
More Alternate Price Projections 106
External Retracements Help Identify the Final Section of a Trend or Correction 110
Pattern Price Targets 113
Price, Pattern, and Momentum 120
No Excuse 122
CHAPTER 5 Beyond Traditional Cycles 125
Time Retracements and Corrections 126
Alternate Time Projections Narrow the Time Retracement Range 128
More Time Factors 131
The Time Target Zone 132
Time Bands 142
More Time Factors 149
Conclusion 151
CHAPTER 6 Entry Strategies and Position Size 153
Entry Strategy 1: Trailing One-Bar Entry and Stop 154
Entry Strategy 2: Swing Entry and Stop 164
Position Size 172
Conclusion 176
CHAPTER 7 Exit Strategies and Trade Management 177
Multiple-Unit Trading 178
Risk/Reward Ratios 179
Exit Strategies 180
Trade Management 182
Trade Only the High Probability, Optimum Setups 211
PART TWO Trading the Plan 213
CHAPTER 8 Real Traders, Real Time 215
Adam Sowinski (Slorzewo, Poland) 216
Jagir Singh (London, United Kingdom) 220
Cees Van Hasselt (Breda, The Netherlands) 228
Kerry Szymanski (Tucson, Arizona) 232
Derrik Hobbs (Warsaw, Indiana) 236
Carolyn Boroden (Scottsdale, Arizona) 241
Jaime Johnson (Encinitas, California, and Bogata, Columbia) 245
Chapter Summary 248
CHAPTER 9 The Business of Trading and Other Matters 251
Routines and Trading Records 251
Why Traders Win or Lose 253
Technology, Trading Time Frames, Markets to Trade, and Leverage 256
Trade for Points, Not for Ticks 258
You Can’t Buy Success 258
You CAN Be a Successful Trader 259
More Bar-by-Bar Entry to Exit Trade Examples 261
Glossary 263
Bibliography 275
About the Author 277
Index 279
About the CD-ROM 285
```

## inefficient-markets

Titel: Inefficient Markets: An Introduction to Behavioral Finance
Seiten im PDF: 225

```text
Acknowledgments
1. Are Financial Markets Efficient? 10
2. Noise Trader Risk in Financial Markets 37
3. The Closed End Fund Puzzle 62
4. Professional Arbitrage 98
5. A Model of Investor Sentiment 121
6. Positive Feedback Investment Strategies 163
7. Open Problems 184
Bibliography 207
Index 220
```

## investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed

Titel: Investment Valuation: Tools and Techniques for Determining the Value of Any Asset, Third Edition
Seiten im PDF: 993

```text
CHAPTER 1 Introduction to Valuation 20
A Philosophical Basis for Valuation 20
Generalities about Valuation 21
The Role of Valuation 25
Conclusion 28
Questions and Short Problems 28
CHAPTER 2 Approaches to Valuation 30
Discounted Cash Flow Valuation 30
Relative Valuation 38
Contingent Claim Valuation 42
Conclusion 44
Questions and Short Problems 44
CHAPTER 3 Understanding Financial Statements 46
The Basic Accounting Statements 46
Asset Measurement and Valuation 48
Measuring Financing Mix 55
Measuring Earnings and Proﬁtability 61
Measuring Risk 66
Other Issues in Analyzing Financial Statements 72
Conclusion 74
Questions and Short Problems 74
CHAPTER 4 The Basics of Risk 77
What is Risk? 77
Equity Risk and Expected Return 78
Alternative Models for Equity Risk 90
A Comparative Analysis of Equity Risk Models 95
Models of Default Risk 96
Conclusion 100
Questions and Short Problems 101
CHAPTER 5 Option Pricing Theory and Models 106
Basics of Option Pricing 106
Determinants of Option Value 108
Option Pricing Models 109
Extensions of Option Pricing 126
Conclusion 128
Questions and Short Problems 128
CHAPTER 6 Market Efﬁciency—Deﬁnition, Tests, and Evidence 130
Market Efﬁciency and Investment Valuation 130
What Is an Efﬁcient Market? 131
Implications of Market Efﬁciency 131
Necessary Conditions for Market Efﬁciency 133
Propositions about Market Efﬁciency 133
Testing Market Efﬁciency 135
Cardinal Sins in Testing Market Efﬁciency 139
Some Lesser Sins That Can Be a Problem 140
Evidence on Market Efﬁciency 141
Time Series Properties of Price Changes 141
Market Reaction to Information Events 149
Market Anomalies 153
Evidence on Insiders and Investment Professionals 161
Conclusion 168
Questions and Short Problems 169
CHAPTER 7 Riskless Rates and Risk Premiums 173
The Risk-Free Rate 173
Equity Risk Premium 178
Default Spreads on Bonds 196
Conclusion 199
Questions and Short Problems 199
CHAPTER 8 Estimating Risk Parameters and Costs of Financing 201
The Cost of Equity and Capital 201
Cost of Equity 202
From Cost of Equity to Cost of Capital 229
Best Practices at Firms 240
Conclusion 241
Questions and Short Problems 242
CHAPTER 9 Measuring Earnings 248
Accounting versus Financial Balance Sheets 248
Adjusting Earnings 249
Conclusion 266
Questions and Short Problems 268
CHAPTER 10 From Earnings to Cash Flows 269
The Tax Effect 269
Reinvestment Needs 277
Conclusion 287
Questions and Short Problems 288
CHAPTER 11 Estimating Growth 290
The Importance of Growth 291
Historical Growth 291
Analyst Estimates of Growth 301
Fundamental Determinants of Growth 304
Qualitative Aspects of Growth 320
Conclusion 321
Questions and Short Problems 321
CHAPTER 12 Closure in Valuation: Estimating Terminal Value 323
Closure in Valuation 323
The Survival Issue 337
Closing Thoughts on Terminal Value 339
Conclusion 340
Questions and Short Problems 340
CHAPTER 13 Dividend Discount Models 342
The General Model 342
Versions of the Model 343
Issues in Using the Dividend Discount Model 363
Tests of the Dividend Discount Model 364
Conclusion 367
Questions and Short Problems 368
CHAPTER 14 Free Cash Flow to Equity Discount Models 370
Measuring What Firms Can Return to Their Stockholders 370
FCFE Valuation Models 376
FCFE Valuation versus Dividend Discount Model Valuation 391
Conclusion 395
Questions and Short Problems 395
CHAPTER 15 Firm Valuation: Cost of Capital and Adjusted Present Value Approaches 399
Free Cash ﬂow to the Firm 399
Firm Valuation: The Cost of Capital Approach 402
Firm Valuation: The Adjusted Present Value Approach 417
Effect of Leverage on Firm Value 421
Adjusted Present Value and Financial Leverage 434
Conclusion 438
Questions and Short Problems 438
CHAPTER 16 Estimating Equity Value per Share 442
Value of Nonoperating Assets 442
Firm Value and Equity Value 459
Management and Employee Options 461
Value per Share When Voting Rights Vary 467
Conclusion 469
Questions and Short Problems 470
CHAPTER 17 Fundamental Principles of Relative Valuation 472
Use of Relative Valuation 472
Standardized Values and Multiples 473
Four Basic Steps to Using Multiples 475
Reconciling Relative and Discounted Cash Flow Valuations 485
Conclusion 486
Questions and Short Problems 486
CHAPTER 18 Earnings Multiples 487
Price-Earnings Ratio 487
The PEG Ratio 506
Other Variants on the PE Ratio 516
Enterprise Value to EBITDA Multiple 519
Conclusion 527
Questions and Short Problems 527
CHAPTER 19 Book Value Multiples 530
Price-to-Book Equity 530
Applications of Price–Book Value Ratios 540
Use in Investment Strategies 549
Value-to-Book Ratios 551
Tobin’s Q: Market Value/Replacement Cost 556
Conclusion 558
Questions and Short Problems 558
CHAPTER 20 Revenue Multiples and Sector-Speciﬁc Multiples 561
Revenue Multiples 561
Sector-Speciﬁc Multiples 590
Conclusion 596
Questions and Short Problems 596
CHAPTER 21 Valuing Financial Service Firms 600
Categories of Financial Service Firms 600
What is Unique about Financial Service Firms? 601
General Framework for Valuation 602
Discounted Cash Flow Valuation 603
Asset-Based Valuation 618
Relative Valuation 618
Issues in Valuing Financial Service Firms 624
Conclusion 626
Questions and Short Problems 627
CHAPTER 22 Valuing Firms with Negative or Abnormal Earnings 630
Negative Earnings: Consequences and Causes 630
Valuing Negative Earnings Firms 634
Conclusion 658
Questions and Short Problems 658
CHAPTER 23 Valuing Young or Start-Up Firms 662
Information Constraints 662
New Paradigms or Old Principles: A Life Cycle Perspective 663
Venture Capital Valuation 665
General Framework for Analysis 667
Value Drivers 678
Estimation Noise 680
Implications for Investors 681
Implications for Managers 682
The Expectations Game 682
Conclusion 684
Questions and Short Problems 685
CHAPTER 24 Valuing Private Firms 686
What Makes Private Firms Different? 686
Estimating Valuation Inputs at Private Firms 687
Valuation Motives and Value Estimates 707
Valuing Venture Capital and Private Equity Stakes 712
Relative Valuation of Private Businesses 714
Conclusion 718
Questions and Short Problems 718
CHAPTER 25 Aquisitions and Takeovers 721
Background on Acquisitions 721
Empirical Evidence on the Value Effects of Takeovers 724
Steps in an Acquisition 724
Takeover Valuation: Biases and Common Errors 743
Structuring the Acquisition 744
Analyzing Management and Leveraged Buyouts 749
Conclusion 753
Questions and Short Problems 754
CHAPTER 26 Valuing Real Estate 758
Real versus Financial Assets 758
Discounted Cash Flow Valuation 759
Comparable/Relative Valuation 778
Valuing Real Estate Businesses 780
Conclusion 782
Questions and Short Problems 782
CHAPTER 27 Valuing Other Assets 785
Cash-Flow-Producing Assets 785
Non-Cash-Flow-Producing Assets 794
Assets with Option Characteristics 796
Conclusion 797
Questions and Short Problems 798
CHAPTER 28 The Option to Delay and Valuation Implications 800
The Option to Delay a Project 800
Valuing a Patent 808
Natural Resource Options 815
Other Applications 821
Conclusion 821
Questions and Short Problems 822
CHAPTER 29 The Options to Expand and to Abandon: Valuation Implications 824
The Option to Expand 824
When Are Expansion Options Valuable? 831
Valuing a Firm with the Option to Expand 834
Value of Financial Flexibility 836
The Option to Abandon 839
Reconciling Net Present Value and Real Option Valuations 842
Conclusion 842
Questions and Short Problems 843
CHAPTER 30 Valuing Equity in Distressed Firms 845
Equity in Highly Levered Distressed Firms 845
Implications of Viewing Equity as an Option 847
Estimating the Value of Equity as an Option 850
Consequences for Decision Making 855
Conclusion 858
Questions and Short Problems 858
CHAPTER 31 Value Enhancement: A Discounted Cash Flow Valuation Framework 860
Value-Creating and Value-Neutral Actions 860
Ways of Increasing Value 861
Value Enhancement Chain 878
Closing Thoughts on Value Enhancement 883
Conclusion 884
Questions and Short Problems 884
CHAPTER 32 Value Enhancement: Economic Value Added, Cash Flow Return on Investment, and Other Tools 888
Economic Value Added 889
Cash Flow Return on Investment 903
A Postscript on Value Enhancement 909
Conclusion 910
Questions and Short Problems 910
CHAPTER 33 Probabilistic Approaches in Valuation: Scenario Analysis, Decision Trees, and Simulations 913
Scenario Analysis 913
Decision Trees 918
Simulations 927
An Overall Assessment of Probabilistic Risk-Assessment Approaches 938
Conclusion 940
Questions and Short Problems 940
CHAPTER 34 Overview and Conclusion 944
Choices in Valuation Models 944
Which Approach Should You Use? 945
Choosing the Right Discounted Cash Flow Model 948
Choosing the Right Relative Valuation Model 952
When Should You Use the Option Pricing Models? 956
Conclusion 957
References 958
Index 973
```

## margin-of-safety

Titel: Margin of Safety: Risk-Averse Value Investing Strategies for the Thoughtful Investor
Seiten im PDF: 252

```text
Acknowledgments
Introduction
WHERE MOST INVESTORS STUMBLE 15
1. Speculators and Unsuccessful Investors 16
2. The Nature of Wall Street Works Against Investors 33
3. The Institutional Performance Derby: The Client Is the Loser 50
4. Delusions of Value: The Myths and Misconceptions of Junk Bonds in the 1980s
A VALUE-INVESTMENT PHILOSOPHY 99
5. Defining Your Investment Goals
6. Value Investing: The Importance of a Margin of Safety 105
7. At the Root of a Value-Investment Philosophy 123
8. The Art of Business Valuation 135
THE VALUE-INVESTMENT PROCESS 166
9. Investment Research: The Challenge of Finding Attractive
Investments 167
10. Areas of Opportunity for Value Investors: Catalysts, Market 178
Inefficiencies, and Institutional Constraints
11. Investing in Thrift Conversions 198
12. Investing in Financially Distressed and Bankrupt Securities
13. Portfolio Management and Trading
14. Investment Alternatives for the Individual Investor 235
Glossary
Bibliography
```

## markets-in-profile

Titel: Markets in Profile: Profiting from the Auction Process
Seiten im PDF: 225

```text
Preface Acknowledgments
CHAPTER 1 The Only Constant 22
The Creation of ERISA 25
The Rise and Fall of Relative Performance 25
The Fall of the Great Bull 27
The Rise of Absolute Return 28
Succeeding in an Absolute Return Market Environment 29
Pure, Unbaised Information 31
People Change Markets, Markets Change People 34
CHAPTER 2 Information 36
Fundamental Information 37
Rational or Irrational? 39
Market-Generated Information 40
The Auctions 41
Fair Value 42
Market Proﬁle Fundamentals 43
Authors’ Note 43
Demystifying Market Behavior 48
CHAPTER 3 Timeframes 50
Breaking Down Market Timeframes 52
Scalper 53
Day Trader 53
Short-Term Traders 53
Intermediate Traders/Investors 54
Long-Term Investors 56
Your Timeframe Is your Strategy Cornerstone 60
CHAPTER 4 Auctions and Indicators 62
The Search for Value 63
Concept Review 66
Key Market-Generated Indicators 69
Perfecting the Art of Visualization 77
CHAPTER 5 Long-Term Auctions 80
Auctions in Action 81
The Compound-Auction Process 82
The EBB and Flow of Balance 83
Where Do Trends End and Brackets Begin? 85
Clarity in the Maelstrom 87
The Big Picture 89
Asymmetric Opportunities and Risk 93
Long-Term Strategy Development 95
Assembling the Big Picture: Context within Context 96
CHAPTER 6 Intermediate-Term Auctions 98
Convergence and the Bracketing Process 98
Deﬁning the Intermediate Term 100
The Transition from Bracket to Trends 101
The Transition from Trend to Bracket 103
The Convergence of Intellect and Emotion 106
Accelerate the Learning Process 107
Prelude to a Sea Change 108
Hear the Bells A-Ringing 115
Countertrend Auctions 115
The Quest to Do Better than ‘‘Normal’’ 117
Oh, the Difference a Few Points Makes 118
CHAPTER 7 Short-Term Trading 120
Analyzing Short-Term Markets 122
Common Mind Traps 125
When and Where to Look for Short-Term Trades 126
Opportunities Around Intermediate-Term Brackets 127
Technical Indicators 127
Your Own Worst Enemy: Your Brain 131
Seeking the ‘‘Exceptionally Tasty Patterns’’ 133
All Prices and Opportunities Are Not Equal 137
Ongoing Forensic Investigation 142
Looking for the All-Important Reference Points 145
Never Be a Laggard 150
A Golden Opportunity 151
Fade the Extremes, Go with Breakouts 153
‘‘The Expert Reasons Contextually’’ 158
CHAPTER 8 Day Trading Is for Everyone 162
What’s a Day Trader to Do? 163
What You Don’t Do May Be More Important than What You Do 166
The Real World in Action 167
Top Down 173
Lack of Conviction 173
Flight to Safety 174
Inventory Imbalances 175
Correction of Inventory Imbalances 176
Trend Traders’ Trap 178
Market Condition 179
Yesterday’s Trade 183
Example 1 183
Example 2 186
Example 3 188
Trader Checklist 191
The Market Is Open 192
Open-Drive 192
Open-Test-Drive 196
Open-Rejection-Reverse 199
Open-Auction 202
Day Trader’s Checklist 202
Example 1 204
Example 2 206
Example 3 209
Practice, Practice, Practice 211
CHAPTER 9 Proﬁting from Market-Generated Information 214
Timeframe Diversiﬁcation 215
The New Paradigm 217
Appendix A: Market Update 220
About the Authors 222
Index 224
```

## mind-over-markets

Titel: Mind Over Markets, Updated Edition
Seiten im PDF: 370

```text
Preface Acknowledgments
CHAPTER 1 Introduction 21
CHAPTER 2 Novice 27
Laying the Foundation 29
The Auction 29
Organizing the Day 30
Challenging the Rules 35
The Role of the Marketplace 36
Going with the Crowd 37
Introduction to Day Timeframe Structure 39
Normal Day 39
Dynamics 39
Structural Characteristics 41
Normal Variation of a Normal Day 41
Dynamics 41
Structural Characteristics 43
Trend Day 43
Dynamics 43
Structural Characteristics 43
Double-Distribution Trend Day 45
Dynamics 45
Structural Characteristics 45
Nontrend Day 47
Dynamics 47
Structural Characteristics 47
Neutral Day 47
Dynamics 47
Structural Characteristics 48
Day Type Summary 51
CHAPTER 3 Advanced Beginner 53
Building the Framework 54
The Big Picture: Market Structure, Trading Logic, and Time 54
A Synthesis: Structure, Time, and Logic 55
Ease of Learning 56
Amount of Information 56
Recognition Speed 57
Trade Location 57
Conﬁdence Level 57
Summary 58
Evaluating Other Timeframe Control 58
Other Timeframe Control on the Extremes 60
Tails (or Extremes) 60
Range Extension 60
Other Timeframe Control in the Body of the Proﬁle 60
TPO 61
Initiative versus Responsive Activity 65
Trending versus Bracketed Markets 69
Key Elements—A Brief Discussion 71
Trending Markets 74
Bracketed Markets 74
The Two Big Questions 76
CHAPTER 4 Competent 79
Doing the Trade 79
Section I 80
Day Timeframe Trading 80
Day Timeframe Directional Conviction 81
Opening Call 81
The Open 82
The Open as a Gauge of Market Conviction 83
Open-Drive 83
Open-Test-Drive 85
Open-Rejection-Reverse 88
Open-Auction 89
Open-Auction in Range 90
Open-Auction out of Range 91
Summary 93
Opening’s Relationship to Previous Day—Estimating Daily Range Potential 94
Open within Value—Acceptance 95
Rejection (Breakout) 99
Open outside of Value but within Range—Acceptance 100
Rejection (Breakout) 103
Open outside of Range—Acceptance 104
Rejection 105
Summary 105
April 13,1989 106
Crude Oil 107
S&P 500 107
Gold 110
Japanese Yen 112
Soybeans 112
Treasury Bonds 112
Summary 115
Day Timeframe Auction Rotations 116
Two-Timeframe Markets 117
One-Timeframe Markets 117
Using Auction Rotations to Evaluate Other Timeframe Control 117
Structure 119
Half-Hour Auctions 120
Extremes 120
Range Extension 121
Time 121
Identifying Timeframe Transition 122
December Swiss Franc, October 12, 1987 123
Y to E: One-Timeframe Buying 124
E: Time 124
Y to F: Auction Test 124
G: Transition Conﬁrmation 124
E to H: One-Timeframe Selling 125
H: Auction Test 125
I: Transition Conﬁrmation 125
H-J: One-Timeframe Buying 125
Summary 125
Auction Failures 125
Excess 130
Signs of Excess 131
The Rotation Factor 132
Monitoring the POC or Fairest Price 135
9:30 a.m. Figure 4.30 136
10:00 a.m. Figure 4.31 138
10:30 a.m. Figure 4.32 139
Noon Figure 4.33 139
2:00 p.m. Figure 4.34 139
The Close 140
Day Timeframe Visualization and Pattern Recognition 142
Short-Covering Rallies 143
Long-Liquidation Breaks 147
Summary of Short Covering and Long Liquidation 148
Ledges 149
Summary 150
Highand Low-Volume Areas 151
High-Volume Areas 151
Identifying High-Volume Levels 152
High-Volume Examples 154
Low-Volume Areas 158
Low-Volume Examples 160
Summary 164
Summary—Day Timeframe Trading 165
Section II 165
Long-Term Trading 165
Long-Term Directional Conviction 166
Attempted Direction: Which Way Is the Market Trying to Go? 166
Auction Rotations 167
Range Extension 167
Long-Term Excess 170
Island Days 172
Long-Term Tails 172
Gaps 175
Summary 175
Buying/Selling Composite Days 175
Summary 177
Directional Performance: Is the Market Doing a Good Job in its Attempts to Get There? 177
Volume 178
Evaluating Changes in Volume 178
Volume as a Measure of Directional Performance 178
Value-Area Placement 179
Evaluating Directional Performance through Combined Volume and Value-Area Placement 180
Value-Area Width 189
Summary: Long-Term Activity Record 191
Long-Term Auction Rotations 203
Brackets 203
Trade Location in a Bracketed Market 208
Rule 1: Monitor Market Direction and Location within the Current Bracket 209
Rule 2: Markets Generally Test the Bracket Extreme More Than Once 210
Rule 3: Markets Fluctuate within Bracketed Regions 210
Rule 4: Monitor Activity Near the Bracket Extremes for Acceptance/Rejection 212
Transition: Bracket to Trend 212
Trends 213
Trade Location in a Trending Market 213
Monitoring Trends for Continuation 216
Transition: Trend to Bracket 217
Detailed Analysis of a Developing Market 221
Bracket Reference Points 221
Region A (Figure 4.87) 223
Region B (Figure 4.88) 225
Region C (Figure 4.89) 227
Region D (Figure 4.90) 228
Long-Term Auction Failures 230
Long-Term Short Covering and Long Liquidation 234
Applications 244
Corrective Action 245
The Function of Corrective Action 246
Summary 248
Long-Term Proﬁles 248
Using Long-Term Proﬁles 249
The Long-Term Proﬁle in Action 249
Region A (Figures 4.98 and 4.99) 251
Region B (Figures 4.100 and 4.101) 255
Summary 258
Special Situations 258
3 to I Days 259
Neutral-Extreme Days 261
The Value-Area Rule 264
Summary 266
Spikes 267
Acceptance versus Rejection 267
Openings within the Spike 267
Openings outside the Spike 269
Bullish Openings 269
Bearish Openings 272
Spike Reference Points 272
Balance-Area Breakouts 272
Gaps 280
Day Timeframe Signiﬁcance of Gaps 280
Summary 285
Markets to Stay Out Of 285
Nontrend Days 286
Nonconviction Days 286
Long-Term Nontrend Markets 287
News-Inﬂuenced Markets 289
Summary 289
News 289
Summary 294
Beyond the Competent Trader 295
CHAPTER 5 Proﬁcient 297
Self-Understanding: Becoming a Successful Trader 299
Self-Observation 301
The Whole-Brained Trader 302
The Left Hemisphere 303
The Right Hemisphere 303
Combining the Two Hemispheres 303
Strategy 304
A Business Strategy 305
Capital 305
Location 306
Timing 306
Information 307
Know Your Competition 307
Know Yourself 308
Consistent, Daily Execution 308
Inventory 308
Risk 309
Goals 310
Record Keeping and Performance 310
Dedication 310
Applications 311
Summary 312
CHAPTER 6 The Expert Trader 315
CHAPTER 7 Experience 317
Set Aside Your Expectations 317
Mind over Markets in Proﬁle 318
Market-Understanding and Self-Understanding 320
Perfect Practice Makes Perfect 320
Blinded by Price 320
Be Prepared 321
Perspective 322
Overnight Inventory 325
Gaps Can Be Gold 327
Gaining an Edge 328
The Fairest Price Revealed 329
Thinking Statistically 331
The Trader’s Dilemma 331
The Most Important Omission from the First Printing in 1990 332
Emotional Markets 333
A Landscape View of the Market 334
Personal Evolution 335
Hierarchy of Information 336
Timeframe Control—Who Is Dominating the Current Session? 337
Markets Are Visual 338
Destination Trades 339
The Opening 339
Trends 340
Daily Perspective 342
Cognitive Dissonance 342
Imagination 345
False Certainty 346
Anomalies 346
Market Logic 348
We Are All Day Traders 349
APPENDIX 1 Value-Area Calculation 351
Volume Value-Area Calculation 351
TPO Value-Area Calculation 352
APPENDIX II TPO versus Volume Proﬁles 355
Single Price Level Distortions 356
End of Day Total Volume versus Ongoing Volume throughout the Day 357
Anomalies 357
Too Focused on Volume 359
Conclusion 359
Suggested Readings 361
About the Authors 363
Index 365
```

## option-volatility-and-pricing

Titel: Option Volatility and Pricing, Second Edition
Seiten im PDF: 588

```text
Preface
1 Financial Contracts 18
Buying and Selling 22
Notional Value of a Forward Contract 23
Settlement Procedures 23
Market Integrity 27
2 Forward Pricing 29
Physical Commodities (Grains, Energy Products, Precious Metals, etc.) 31
Stock 32
Bonds and Notes 34
Foreign Currencies 34
Stock and Futures Options 36
Arbitrage 36
Dividends 39
Short Sales 40
3 Contract Specifications and Option Terminology 43
Contract Specifications 43
Option Price Components 49
4 Expiration Profit and Loss 54
Parity Graphs 55
5 Theoretical Pricing Models 69
The Importance of Probability 70
A Simple Approach 74
The Black-Scholes Model 78
6 Volatility 86
Random Walks and Normal Distributions 86
Mean and Standard Deviation 90
Forward Price as the Mean of a Distribution 93
Volatility as a Standard Deviation 94
Scaling Volatility for Time 95
Volatility and Observed Price Changes 97
A Note on Interest-Rate Products 98
Lognormal Distributions 99
Interpreting Volatility Data 102
7 Risk Measurement I 114
The Delta 117
The Gamma 122
The Theta 125
The Vega 127
The Rho 128
Interpreting the Risk Measures 129
8 Dynamic Hedging 136
Original Hedge 139
9 Risk Measurement II 152
Delta 152
Theta 158
Vega 162
Gamma 166
Lambda (Λ) 171
10 Introduction to Spreading 175
What Is a Spread? 176
Option Spreads 182
11 Volatility Spreads 186
Straddle 187
Strangle 188
Butterfly 190
Condor 193
Ratio Spread 196
Christmas Tree 199
Calendar Spread 199
Time Butterfly 208
Effect of Changing Interest Rates and Dividends 209
Diagonal Spreads 213
Choosing an Appropriate Strategy 216
Adjustments 218
Submitting a Spread Order 220
12 Bull and Bear Spreads 227
Naked Positions 227
Bull and Bear Ratio Spreads 228
Bull and Bear Butterflies and Calendar Spreads 229
Vertical Spreads 231
13 Risk Considerations 245
Volatility Risk 246
Practical Considerations 252
How Much Margin for Error? 257
Dividends and Interest 257
What Is a Good Spread? 258
14 Synthetics 271
Synthetic Underlying 271
Synthetic Options 273
Using Synthetics in a Spreading Strategy 277
Iron Butterflies and Iron Condors 278
15 Option Arbitrage 282
Options on Futures 285
Locked Futures Markets 287
Options on Stock 288
Arbitrage Risk 291
16 Early Exercise of American Options 310
Arbitrage Boundaries 311
Early Exercise of Call Options on Stock 317
Early Exercise of Put Options on Stock 320
Impact of Short Stock on Early Exercise 323
Early Exercise of Options on Futures 323
Protective Value and Early Exercise 326
Pricing of American Options 327
Early Exercise Strategies 335
Early Exercise Risk 337
17 Hedging with Options 339
Protective Calls and Puts 340
Covered Writes 342
Collars 346
Complex Hedging Strategies 349
Hedging to Reduce Volatility 351
Portfolio Insurance 353
18 The Black-Scholes Model 356
n(x ) and N(x ) 362
A Useful Approximation 368
The Delta 370
The Theta 372
Maximum Gamma, Theta, and Vega 372
19 Binomial Option Pricing 376
A Risk-Neutral World 376
Valuing an Option 378
The Delta 383
The Gamma 385
The Theta 385
Vega and Rho 386
The Values of u and d 386
Gamma Rent 387
American Options 388
Dividends 390
20 Volatility Revisited 398
Historical Volatility 399
Volatility Forecasting 409
Implied Volatility as a Predictor of Future Volatility 412
Forward Volatility 422
21 Position Analysis 428
Some Thoughts on Market Making 445
Stock Splits 456
22 Stock Index Futures and Options 459
What Is an Index? 459
Stock Index Futures 468
Stock Index Options 476
23 Models and the Real World 481
Markets Are Frictionless 482
Interest Rates Are Constant over the Life of an Option 484
Volatility Is Constant over the Life of the Option 486
Trading Is Continuous 489
Expiration Straddles 494
Volatility Is Independent of the Price of the Underlying Contract 496
Underlying Prices at Expiration Are Lognormally Distributed 496
Skewness and Kurtosis 499
24 Volatility Skews 502
Modeling the Skew 507
Skewness and Kurtosis 513
Skewed Risk Measures 516
Shifting the Volatility 518
Skewness and Kurtosis Strategies 519
Implied Distributions 524
25 Volatility Contracts 529
Realized Volatility Contracts 530
Implied Volatility Contracts 532
Trading the VIX 541
Replicating a Volatility Contract 552
Volatility Contract Applications 554
Afterword: A Final Thought 556
A Glossary of Option Terminology 557
B Some Useful Math 571
Rate-of-Return Calculations 571
Normal Distributions and Standard Deviation 572
Volatility 574
Index 576
```

## practical-portfolio-performance-measurement-and-attribution-bacon-carl-r

Titel: Practical Portfolio Performance Measurement and Attribution
Seiten im PDF: 393

```text
Acknowledgements
1 Introduction 15
Why measure portfolio performance? 15
The performance measurement process 16
The purpose of this book 16
Role of performance measurers 16
Book structure 17
2 The Mathematics of Portfolio Return 19
Simple return 19
Money-weighted returns 21
Internal rate of return (IRR) 21
Simple internal rate of return 21
Modiﬁed internal rate of return 22
Simple Dietz 24
ICAA method 25
Modiﬁed Dietz 26
Time-weighted returns 27
True time-weighted 27
Unit price method 28
Time-weighted versus money-weighted rates of return 30
Approximations to the time-weighted return 32
Index substitution 32
Regression method (or method) 33
Analyst’s test 33
Hybrid methodologies 34
Linked modiﬁed Dietz 35
BAI method (or linked IRR) 35
Which method to use? 35
Self-selection 36
Annualised returns 41
Return hiatus 42
Continuously compounded returns 42
Grossand net-of-fee calculations 43
Estimating grossand net-of-fee returns 44
Initial fees 46
Portfolio component returns 46
Component weight 46
Short positions 48
Overlay strategies 48
Carve-outs 48
Multi-period component returns 49
Base currency and local returns 49
3 Benchmarks 52
Benchmarks 52
Benchmark attributes 52
Commercial indexes 52
Calculation methodologies 53
Aggregate price index (price-weighted index) 53
Geometric (or Jevons-type) index 54
Market capitalisation index 54
Laspeyres index 54
Paasche index 55
Marshall–edgeworth index 55
Fisher index 55
Equal-weighted indexes 55
Fundamental indexes 56
Currency effects in benchmark 56
Hedged indexes 56
Customised (or composite) indexes 57
Fixed weight and dynamised benchmarks 58
Capped indexes 58
Blended (or spliced) indexes 59
Money-weighted benchmarks 60
Benchmark statistics 60
Index turnover 60
Up capture indicator 60
Down capture indicator 60
Up number ratio 61
Down number ratio 61
Up percentage ratio 61
Down percentage ratio 61
Percentage gain ratio 61
Peer groups and universes 61
Percentile rank 62
Random portfolios 63
Notional funds 63
Normal portfolio 64
Growth and value 64
Excess return 64
Arithmetic excess return 64
Geometric excess return 65
Performance fees 68
Symmetrical performance fees (or fulcrum fees) 68
Asymmetrical performance fees 69
Performance fee structures 70
Sliding scale 70
Performance fee caps 70
Hurdle rate 71
Crystallisation 71
High water mark 71
Equalisation 71
4 Risk 73
Deﬁnition of risk 73
Risk management versus risk control 73
Risk aversion 74
Risk measures 74
Ex post and ex ante 74
Variability 74
Mean absolute deviation 74
Variance 75
Standard deviation 75
Frequency and number of data points 76
Sharpe ratio (reward to variability) 76
Risk-adjusted return: M2 79
M2 excess return 80
Differential return 80
GH1 (Graham and Harvey 1) 81
GH2 (Graham and Harvey 2) 82
Regression analysis 82
Regression equation 83
Regression alpha ( R) 83
Regression beta ( R) 83
Regression epsilon ( R) 83
Capital asset pricing model (CAPM) 84
Beta ( ) (systematic risk or volatility) 84
Jensen’s alpha (or Jensen’s measure or Jensen’s differential return or ex post alpha) 84
Bull beta ( ) 84
Bear beta ( ) 85
Beta timing ratio 85
Covariance 85
Correlation ( ) 85
Correlation and risk-adjusted return: M3 86
R2 (or coefﬁcient of determination) 87
Systematic risk 87
Speciﬁc or residual risk 87
Treynor ratio (reward to volatility) 87
Modiﬁed Treynor ratio 89
Appraisal ratio (or Treynor–Black ratio) 89
Modiﬁed Jensen 89
Fama decomposition 89
Selectivity 90
Diversiﬁcation 90
Net selectivity 90
Relative risk 90
Tracking error 90
Information ratio 92
Return distributions 93
Normal (or Gaussian) distribution 93
The central limit theorem 93
Skewness (Fisher’s or moment skewness) 95
Sample skewness 96
Kurtosis (Pearson’s kurtosis) 96
Sample kurtosis 96
Bera–Jarque statistic 97
Risk-adjusted performance measures for hedge funds 97
Drawdown 99
Average drawdown 99
Maximum drawdown 99
Largest individual drawdown 99
Recovery time (or drawdown duration) 99
Drawdown deviation 100
Ulcer index 100
Pain index 101
Calmar ratio 101
Sterling ratio 101
Sterling–Calmar ratio 102
Burke ratio 102
Modiﬁed Burke ratio 103
Martin ratio (or ulcer performance index) 103
Pain ratio 103
Lake ratio 103
Peak ratio 104
Downside risk (or semi-standard deviation) 104
Upside risk 104
Shortfall risk (or downside frequency) 106
Omega ratio ( ) 106
Bernardo and Ledoit (or gain–loss) ratio 107
d ratio 107
Omega–Sharpe ratio 107
Sortino ratio 108
Kappa ( l) 108
Upside potential ratio 109
Volatility skewness 109
Variability skewness 110
Adjusted Sharpe ratio 111
Skewness–kurtosis ratio 111
Prospect ratio 112
Value at risk (VaR) 112
Variance–covariance (or parametric) 112
Historical simulation (or non-parametric) 112
Monte Carlo simulation 113
VaR ratio 113
Reward to VaR ratio 113
Conditional VaR (or expected shortfall) 113
Conditional Sharpe ratio 113
Modiﬁed VaR 114
Modiﬁed Sharpe ratio 114
Return adjusted for downside risk 114
M2 for Sortino 114
Omega excess return 115
Hurst index 116
Fixed Income Risk 116
Duration (or volatility) 116
Macaulay duration 116
Modiﬁed duration 117
Macaulay–Weil duration 117
Portfolio duration 117
Effective duration (or option-adjusted duration) 119
Duration to worst 119
Convexity 120
Modiﬁed convexity 120
Effective convexity 120
Duration beta 120
Reward to duration 120
Which risk measures to use? 120
Risk efﬁciency ratio 121
Fund rating systems 121
Risk control structure 126
5 Performance Attribution 128
Arithmetic attribution 128
Brinson, Hood and Beebower 129
Asset allocation 129
Security (or stock) selection 130
Interaction 131
Brinson and Fachler 136
Interaction 137
Geometric excess return attribution 140
Asset allocation 141
Stock selection 141
Sector weights 144
6 Multi-currency Attribution 146
Ankrim and Hensel 146
Karnosky and Singer 151
Geometric multi-currency attribution 157
Na¨ıve currency attribution 157
Compounding effects 159
Geometric currency allocation 164
Currency timing 165
Interest rate differentials 166
Revised currency allocation 171
Revised country allocation 172
Incorporating forward currency contracts 174
Other currency issues 181
7 Fixed Income Attribution 182
The yield curve 182
Yield to maturity (or gross redemption yield) 182
Coupon yield curve 182
Par yield curve 182
Zero-coupon (or spot) curve 183
Wagner and Tito 183
Weighted duration attribution 184
Geometric ﬁxed income attribution 189
Campisi framework 192
Yield curve analysis 198
Shift 198
Twist (or slope) 199
Curvature (or butterﬂy) 199
Carry 199
Credit (or spread) 200
Yield curve decomposition 200
8 Multi-period Attribution 201
Smoothing algorithms 201
Carino 201
Menchero 204
GRAP method 206
Frongello 209
Davies and Laker 211
Multi-period geometric attribution 214
Annualisation of excess return 216
Attribution annualisation 217
9 Further Attribution Issues 219
Attribution variations 219
Contribution analysis (or absolute return attribution) 219
Return (or regression)-based attribution 219
Holding-based (or buy/hold) attribution 219
Transaction-based attribution 220
Security-level attribution 220
Transaction costs 222
Off-benchmark (or zero-weight sector) attribution 223
Multi-level attribution 225
Balanced attribution 231
Lookthrough attribution (or fund of funds attribution) 231
Attribution standards 231
Evolution of performance attribution methodologies 232
Risk-adjusted attribution 233
Selectivity 234
10 Performance Measurement for Derivatives 237
Futures 237
Equity index future 237
Libor (London interbank offered rate) 238
Attribution including equity index futures 238
Leverage (or gearing) 242
Forward foreign exchange (FFX) contract (or currency forward) 245
Swaps 245
Interest rate swaps 246
Total return swap 246
Credit default swap 246
Equity index swaps 246
Contracts for difference (CFD) 247
Options 247
Option price sensitivity (the Greeks) 248
Warrants 249
Convertible bonds 249
Attribution analysis using options, warrants and convertible bonds 250
Market neutral attribution 251
Attribution for 130/30 funds (or extended short funds) 253
11 Performance Presentation Standards 256
Why do we need performance presentation standards? 256
Global Investment Performance Standards (GIPS R ) 257
Advantages for asset managers 257
The standards 259
Composites 259
Presentation 260
Calculation 260
Claim of compliance 261
Structure of the standards 261
Veriﬁcation 262
Veriﬁcation/practitioners subcommittee 263
Interpretations subcommittee 263
Guidance statements 263
Deﬁnition of ﬁrm 264
Carve-outs 264
Signiﬁcant cash ﬂows 265
Portability 265
Supplemental information 266
Error correction 266
Measures of dispersion 267
Equal-weighted standard deviation 267
Asset-weighted dispersion 267
High–low 267
Interquartile range 267
Achieving compliance 268
Maintaining compliance 268
Appendix A Simple Attribution 270
Appendix B Multi-currency Attribution Methodology 273
Appendix C EIPC Guidance for Users of Attribution Analysis 280
Appendix D European Investment Performance Committee – Guidance on Performance Attribution Presentation 284
Appendix E The Global Investment Performance Standards 296
Appendix F Guidance Statement on Composite Deﬁnition 333
Appendix G Sample Global Investment Performance Standards Presentation 343
Appendix H Calculation Methodology Guidance Statement 345
Appendix I Deﬁnition of Firm Guidance Statements 354
Appendix J Treatment of Carve-outs Guidance Statement 360
Appendix K Signiﬁcant Cash Flow Guidance Statement 365
Appendix L Guidance Statement on Performance Record Portability 370
AppendixM Guidance Statement on the Use of Supplemental Information 374
Appendix N Guidance Statement on Recordkeeping Requirements of the GIPS Standards 378
Appendix O Useful Websites 385
Bibliography 386
Index 390
```

## quantitative-financial-analytics

Titel: Quantitative Financial Analytics: The Path to Investment Profits
Seiten im PDF: 621

```text
Dedication Preface About the Authors About the Cover
1. The Challenge: Can You Attain Wealth in Today’s Investment Environment?
1 INTRODUCTION 24
THE NATURE OF INVESTMENT MANAGEMENT 26
INVESTMENT MEDIA AND THE ENVIRONMENT 28
CAN YOU MAKE MONEY IN THE STOCK MARKET? 29
THE STOCK MARKET AS A SPECULATIVE INSTITUTION 31
FINANCIAL INFORMATION 36
THE SECURITIES MARKETS 38
TRADING SECURITIES 41
REGULATION OF SECURITIES MARKETS 43
MARGIN PURCHASES 45
INSIDER TRADING 46
SHORT SELLING 49
STOCK MARKET INDICATORS 50
THE 1929 CRASH 53
SUMMARY 55
REFERENCES 58
2. Financial Mathematics 60
INTRODUCTION 60
Axiom of Value 61
Axiom of Time 61
Axiom of Time Value of Money (TVOM) 63
FUTURE AND PRESENT VALUE 64
Simple and Compound Interest 64
Continuous Compounding 65
Annuity Values 66
Present Value and Discounting 67
Capitalization of an Income Stream 69
FINANCIAL RETURNS 69
Gross Returns 70
Incremental Returns 72
Summary Measures 74
SUMMARY 79
PROBLEMS 80
REFERENCES 81
3. The Securities Markets and Macroeconomics 82
THE SECURITIES MARKETS 82
Securities of the U.S. Government 83
Municipal Securities 84
Bankers’ Acceptances 85
Negotiable Certiﬁcates of Deposit and Commercial Paper 86
Eurodollars and Non-U.S. Money-Market Instruments 87
THE CAPITAL MARKET 88
Long-Term Debt Instruments 90
Equity Securities 96
MACROECONOMIC INFLUENCES UPON THE MONEY AND CAPITAL MARKETS 97
Investment and Saving Equilibrium 101
THE NEOCLASSICAL MONETARIST VIEW 108
INTEREST RATE TERM STRUCTURE 114
Example 118
Term Structure Theory: Other Hypotheses and Implications 119
Examples 122
SUMMARY 123
PROBLEMS 124
REFERENCES 130
4. Financial Statement Analysis 132
RATIO ANALYSIS 132
FINANCIAL STATEMENTS 134
Group I — Liquidity 137
Group II — Proﬁt Ratios 138
Group III — Turnover Ratios 139
Group IV — Return on Investment Ratios 140
Group V — Leverage and Capital Structure Ratios . . 141
Group VI — Asset-Relation Ratios 143
Group VII — Common Stock Security Ratios 144
Group VIII — Yield and Price Ratios 145
Common Size Analysis 146
ADJUSTMENTS TO FINANCIAL STATEMENTS 155
FINANCIAL STATEMENTS AND ACCOUNTING DATA 161
FINANCIAL ANALYSIS FOR MERGERS AND ACQUISITIONS 162
DEAL STRUCTURE 163
INSTALLMENT SALES ANALYSIS 163
CORPORATE STRUCTURE FOR MERGERS AND ACQUISITIONS 167
ACCOUNTING FOR MERGERS AND ACQUISITIONS 173
SPECIAL INDUSTRY RATIOS 174
Railroads 174
Regulated (Public) Utilities 175
Airlines 176
Commercial Banks 176
Life Insurance Companies 177
Property and Casualty Companies 177
Mutual Funds 178
SUMMARY 180
PROBLEMS 183
REFERENCES 191
5. Forecasting Techniques 194
INTRODUCTION TO FORECASTING 194
FORECAST ACCURACY MEASURES 195
NA¨IVE FORECASTS 196
SMOOTHING TECHNIQUES 200
STOCHASTIC MODELING 202
TIME SERIES ANALYSIS 208
REGRESSION AND CORRELATION ANALYSIS 209
Examples 210
INDEPENDENT VARIABLES AND SENSITIVITY ANALYSIS 211
SUMMARY 214
PROBLEMS 216
REFERENCES 217
6. Analysis of Fixed Income Securities 218
FORECASTS AND BOND ANALYSIS 218
COVERAGE RATIOS AND INCOME SECURITY 223
PROTECTION IN CASE OF FINANCIAL DIFFICULTY 226
THE RISK STRUCTURE OF INTEREST RATES 231
METHODS OF PRINCIPAL REPAYMENT 240
PREDICTION OF FUTURE DEFAULT 244
HOLDING PERIOD RISKS 246
BOND TABLES AND BOND-RATING AGENCIES 249
ANALYSIS OF MUNICIPAL BONDS 255
ANALYSIS OF PREFERRED STOCK 257
CONTINUING THE ANALYSIS OF AMERICAN FUNERAL SUPPLIES 259
SUMMARY 269
PROBLEMS 271
REFERENCES 282
7. Analysis of Common Stocks 284
COMMON STOCK BASICS 284
Determining Capital Outlays and Future Financing 286
Common Stock Valuation Models 291
Holding-Period Returns 295
The Dividend Stream — Earnings Multiplier Model 297
An Illustration of Estimating Common Stock Returns 300
GROWTH AND RISK ANALYSIS 302
MERGERS AND GROWTH 310
After-Tax Returns and Growth 315
RISKINESS OF STOCKS 317
RISK MEASURES FOR COMMON STOCK RETURNS 323
Growth-Rate Equations for the Levered Firm 328
Common Stocks: Further Considerations 331
Example 333
STOCK PRICES AND THE ISSUANCE OF NEW SHARES 335
Example 337
Example 341
FINANCIAL ANALYSIS AND ACCOUNTING DATA 342
CONVERTIBLE SECURITIES 344
SUMMARY 353
PROBLEMS 361
REFERENCES 380
8. Futures and Options 382
INTRODUCTION 382
A Famous Example 384
Futures 386
WARRANTS 391
Common Stock Subscription Rights 403
Example 405
Warrants, Convertibles, and Dilution 406
Options 407
SUMMARY 411
PROBLEMS 414
REFERENCES 418
9. Risk, Uncertainty, Utility and Portfolio Theory 420
UTILITY THEORY 420
VON NEUMANN–MORGENSTERN UTILITY 426
INDIFFERENCE CURVES 429
PORTFOLIO THEORY 438
Example 457
SUMMARY 458
PROBLEMS 461
REFERENCES 466
10. Capital Market Theory, Eﬃciency, and Imperfections 468
CAPITAL MARKET THEORY 468
THE CAPITAL MARKET LINE (CML) 473
THE SECURITY MARKET LINE (SML) 475
PORTFOLIO EVALUATION 478
ADDITIONAL TOPICS IN PORTFOLIO MANAGEMENT 484
CAPITAL MARKETS: EFFICIENCY AND IMPERFECTIONS 500
CAPITAL MARKETS AND THE REAL WORLD 505
EXPECTATIONS, CONVERGENCE, AND THE EFFICIENT MARKET HYPOTHESIS 508
Example: AFS, A Graham & Dodd Approach 515
CAPITAL ALLOCATION EFFECTS 522
SUMMARY 525
PROBLEMS 527
REFERENCES 531
Appendix A. Time Value of Money 534
PRESENT AND FUTURE VALUE FACTORS 534
INTERNAL RATE OF RETURN (IRR) CALCULATION 536
PROBLEMS 541
Appendix B. Financial Statistics 544
PROBABILITY, RANDOM VARIABLES, AND MEASURES OF LOCATION, DISPERSION AND SHAPE 544
Examples 548
THE NORMAL DISTRIBUTION 550
Examples 552
SAMPLING AND THE t-DISTRIBUTION 552
Examples 553
COVARIANCE 555
REGRESSION AND CORRELATION ANALYSIS 557
CONDITIONAL PROBABILITY DISTRIBUTIONS 564
EXPECTED VALUES AND VARIANCES OF TWO OR MORE RANDOM VARIABLES 566
PROBLEMS 568
REFERENCES 574
Appendix C. Company Data 576
IMPORTANCE OF REAL WORLD DATA 576
SERVICE CORPORATION INTERNATIONAL (SCI) 576
Appendix D. Selected Snapshot Data 606
SELECTED SNAPSHOT DATA 606
Index 616
```

## quantitative-risk-management

Titel: Quantitative Risk Management: Concepts, Techniques and Tools
Seiten im PDF: 554

```text
Preface
1 Risk in Perspective 17
1.1 Risk 17
1.1.1 Risk and Randomness 17
1.1.2 Financial Risk 18
1.1.3 Measurement and Management 19
1.2 A Brief History of Risk Management 21
1.2.1 From Babylon to Wall Street 21
1.2.2 The Road to Regulation 24
1.3 The New Regulatory Framework 26
1.3.1 Basel II 26
1.3.2 Solvency 2 29
1.4 Why Manage Financial Risk? 31
1.4.1 A Societal View 31
1.4.2 The Shareholder’s View 32
1.4.3 Economic Capital 34
1.5 Quantitative Risk Management 35
1.5.1 The Nature of the Challenge 35
1.5.2 QRM for the Future 38
2 Basic Concepts in Risk Management 41
2.1 Risk Factors and Loss Distributions 41
2.1.1 General Deﬁnitions 41
2.1.2 Conditional and Unconditional Loss Distribution 44
2.1.3 Mapping of Risks: Some Examples 45
2.2 Risk Measurement 50
2.2.1 Approaches to Risk Measurement 50
2.2.2 Value-at-Risk 53
2.2.3 Further Comments on VaR 56
2.2.4 Other Risk Measures Based on Loss Distributions 59
2.3 Standard Methods for Market Risks 64
2.3.1 Variance–Covariance Method 64
2.3.2 Historical Simulation 66
2.3.3 Monte Carlo 68
2.3.4 Losses over Several Periods and Scaling 69
2.3.5 Backtesting 71
2.3.6 An Illustrative Example 71
3 Multivariate Models 77
3.1 Basics of Multivariate Modelling 77
3.1.1 Random Vectors and Their Distributions 78
3.1.2 Standard Estimators of Covariance and Correlation 80
3.1.3 The Multivariate Normal Distribution 82
3.1.4 Testing Normality and Multivariate Normality 84
3.2 Normal Mixture Distributions 89
3.2.1 Normal Variance Mixtures 89
3.2.2 Normal Mean-Variance Mixtures 93
3.2.3 Generalized Hyperbolic Distributions 94
3.2.4 Fitting Generalized Hyperbolic Distributions to Data 97
3.2.5 Empirical Examples 100
3.3 Spherical and Elliptical Distributions 105
3.3.1 Spherical Distributions 105
3.3.2 Elliptical Distributions 109
3.3.3 Properties of Elliptical Distributions 111
3.3.4 Estimating Dispersion and Correlation 112
3.3.5 Testing for Elliptical Symmetry 115
3.4 Dimension Reduction Techniques 119
3.4.1 Factor Models 119
3.4.2 Statistical Calibration Strategies 121
3.4.3 Regression Analysis of Factor Models 122
3.4.4 Principal Component Analysis 125
4 Financial Time Series 132
4.1 Empirical Analyses of Financial Time Series 133
4.1.1 Stylized Facts 133
4.1.2 Multivariate Stylized Facts 139
4.2 Fundamentals of Time Series Analysis 141
4.2.1 Basic Deﬁnitions 141
4.2.2 ARMA Processes 144
4.2.3 Analysis in the Time Domain 148
4.2.4 Statistical Analysis of Time Series 150
4.2.5 Prediction 152
4.3 GARCH Models for Changing Volatility 155
4.3.1 ARCH Processes 155
4.3.2 GARCH Processes 161
4.3.3 Simple Extensions of the GARCH Model 164
4.3.4 Fitting GARCH Models to Data 166
4.4 Volatility Models and Risk Estimation 174
4.4.1 Volatility Forecasting 174
4.4.2 Conditional Risk Measurement 176
4.4.3 Backtesting 178
4.5 Fundamentals of Multivariate Time Series 180
4.5.1 Basic Deﬁnitions 180
4.5.2 Analysis in the Time Domain 182
4.5.3 Multivariate ARMA Processes 184
4.6 Multivariate GARCH Processes 186
4.6.1 General Structure of Models 186
4.6.2 Models for Conditional Correlation 188
4.6.3 Models for Conditional Covariance 191
4.6.4 Fitting Multivariate GARCH Models 194
4.6.5 Dimension Reduction in MGARCH 195
4.6.6 MGARCH and Conditional Risk Measurement 198
5 Copulas and Dependence 200
5.1 Copulas 200
5.1.1 Basic Properties 201
5.1.2 Examples of Copulas 205
5.1.3 Meta Distributions 208
5.1.4 Simulation of Copulas and Meta Distributions 209
5.1.5 Further Properties of Copulas 211
5.1.6 Perfect Dependence 215
5.2 Dependence Measures 217
5.2.1 Linear Correlation 217
5.2.2 Rank Correlation 222
5.2.3 Coefﬁcients of Tail Dependence 224
5.3 Normal Mixture Copulas 226
5.3.1 Tail Dependence 226
5.3.2 Rank Correlations 231
5.3.3 Skewed Normal Mixture Copulas 233
5.3.4 Grouped Normal Mixture Copulas 234
5.4 Archimedean Copulas 236
5.4.1 Bivariate Archimedean Copulas 236
5.4.2 Multivariate Archimedean Copulas 238
5.4.3 Non-exchangeable Archimedean Copulas 240
5.5 Fitting Copulas to Data 244
5.5.1 Method-of-Moments using Rank Correlation 245
5.5.2 Forming a Pseudo-Sample from the Copula 248
5.5.3 Maximum Likelihood Estimation 250
6 Aggregate Risk 254
6.1 Coherent Measures of Risk 254
6.1.1 The Axioms of Coherence 254
6.1.2 Value-at-Risk 257
6.1.3 Coherent Risk Measures Based on Loss Distributions 259
6.1.4 Coherent Risk Measures as Generalized Scenarios 260
6.1.5 Mean-VaR Portfolio Optimization 262
6.2 Bounds for Aggregate Risks 264
6.2.1 The General Fr´echet Problem 264
6.2.2 The Case of VaR 266
6.3 Capital Allocation 272
6.3.1 The Allocation Problem 272
6.3.2 The Euler Principle and Examples 273
6.3.3 Economic Justiﬁcation of the Euler Principle 277
7 Extreme Value Theory 280
7.1 Maxima 280
7.1.1 Generalized Extreme Value Distribution 281
7.1.2 Maximum Domains of Attraction 283
7.1.3 Maxima of Strictly Stationary Time Series 286
7.1.4 The Block Maxima Method 287
7.2 Threshold Exceedances 291
7.2.1 Generalized Pareto Distribution 291
7.2.2 Modelling Excess Losses 294
7.2.3 Modelling Tails and Measures of Tail Risk 298
7.2.4 The Hill Method 302
7.2.5 Simulation Study of EVT Quantile Estimators 305
7.2.6 Conditional EVT for Financial Time Series 307
7.3 Tails of Speciﬁc Models 309
7.3.1 Domain of Attraction of Fr´echet Distribution 309
7.3.2 Domain of Attraction of Gumbel Distribution 310
7.3.3 Mixture Models 311
7.4 Point Process Models 314
7.4.1 Threshold Exceedances for Strict White Noise 315
7.4.2 The POT Model 317
7.4.3 Self-Exciting Processes 322
7.4.4 A Self-Exciting POT Model 323
7.5 Multivariate Maxima 327
7.5.1 Multivariate Extreme Value Copulas 327
7.5.2 Copulas for Multivariate Minima 330
7.5.3 Copula Domains of Attraction 330
7.5.4 Modelling Multivariate Block Maxima 333
7.6 Multivariate Threshold Exceedances 335
7.6.1 Threshold Models Using EV Copulas 335
7.6.2 Fitting a Multivariate Tail Model 336
7.6.3 Threshold Copulas and Their Limits 338
8 Credit Risk Management 343
8.1 Introduction to Credit Risk Modelling 343
8.1.1 Credit Risk Models 343
8.1.2 The Nature of the Challenge 345
8.2 Structural Models of Default 347
8.2.1 The Merton Model 347
8.2.2 Pricing in Merton’s Model 348
8.2.3 The KMV Model 352
8.2.4 Models Based on Credit Migration 354
8.2.5 Multivariate Firm-Value Models 358
8.3 Threshold Models 359
8.3.1 Notation for One-Period Portfolio Models 360
8.3.2 Threshold Models and Copulas 361
8.3.3 Industry Examples 363
8.3.4 Models Based on Alternative Copulas 364
8.3.5 Model Risk Issues 366
8.4 The Mixture Model Approach 368
8.4.1 One-Factor Bernoulli Mixture Models 369
8.4.2 CreditRisk+ 372
8.4.3 Asymptotics for Large Portfolios 373
8.4.4 Threshold Models as Mixture Models 375
8.4.5 Model-Theoretic Aspects of Basel II 378
8.4.6 Model Risk Issues 380
8.5 Monte Carlo Methods 383
8.5.1 Basics of Importance Sampling 383
8.5.2 Application to Bernoulli-Mixture Models 386
8.6 Statistical Inference for Mixture Models 390
8.6.1 Motivation 390
8.6.2 Exchangeable Bernoulli-Mixture Models 391
8.6.3 Mixture Models as GLMMs 393
8.6.4 One-Factor Model with Rating Effect 397
9 Dynamic Credit Risk Models 401
9.1 Credit Derivatives 402
9.1.1 Overview 402
9.1.2 Single-Name Credit Derivatives 403
9.1.3 Portfolio Credit Derivatives 405
9.2 Mathematical Tools 408
9.2.1 Random Times and Hazard Rates 409
9.2.2 Modelling Additional Information 411
9.2.3 Doubly Stochastic Random Times 413
9.3 Financial and Actuarial Pricing of Credit Risk 416
9.3.1 Physical and Risk-Neutral Probability Measure 417
9.3.2 Risk-Neutral Pricing and Market Completeness 421
9.3.3 Martingale Modelling 424
9.3.4 The Actuarial Approach to Credit Risk Pricing 427
9.4 Pricing with Doubly Stochastic Default Times 430
9.4.1 Recovery Payments of Corporate Bonds 430
9.4.2 The Model 431
9.4.3 Pricing Formulas 432
9.4.4 Applications 434
9.5 Afﬁne Models 437
9.5.1 Basic Results 438
9.5.2 The CIR Square-Root Diffusion 439
9.5.3 Extensions 441
9.6 Conditionally Independent Defaults 445
9.6.1 Reduced-Form Models for Portfolio Credit Risk 445
9.6.2 Conditionally Independent Default Times 447
9.6.3 Examples and Applications 451
9.7 Copula Models 456
9.7.1 Deﬁnition and General Properties 456
9.7.2 Factor Copula Models 460
9.8 Default Contagion in Reduced-Form Models 464
9.8.1 Default Contagion and Default Dependence 464
9.8.2 Information-Based Default Contagion 469
9.8.3 Interacting Intensities 472
10 Operational Risk and Insurance Analytics 479
10.1 Operational Risk in Perspective 479
10.1.1 A New Risk Class 479
10.1.2 The Elementary Approaches 481
10.1.3 Advanced Measurement Approaches 482
10.1.4 Operational Loss Data 484
10.2 Elements of Insurance Analytics 487
10.2.1 The Case for Actuarial Methodology 487
10.2.2 The Total Loss Amount 488
10.2.3 Approximations and Panjer Recursion 492
10.2.4 Poisson Mixtures 498
10.2.5 Tails of Aggregate Loss Distributions 500
10.2.6 The Homogeneous Poisson Process 500
10.2.7 Processes Related to the Poisson Process 503
Appendix 510
A.1 Miscellaneous Deﬁnitions and Results 510
A.1.1 Type of Distribution 510
A.1.2 Generalized Inverses and Quantiles 510
A.1.3 Karamata’s Theorem 511
A.2 Probability Distributions 512
A.2.1 Beta 512
A.2.2 Exponential 512
A.2.3 F 512
A.2.4 Gamma 512
A.2.5 Generalized Inverse Gaussian 513
A.2.6 Inverse Gamma 513
A.2.7 Negative Binomial 514
A.2.8 Pareto 514
A.2.9 Stable 514
A.3 Likelihood Inference 515
A.3.1 Maximum Likelihood Estimators 515
A.3.2 Asymptotic Results: Scalar Parameter 515
A.3.3 Asymptotic Results: Vector of Parameters 516
A.3.4 Wald Test and Conﬁdence Intervals 517
A.3.5 Likelihood Ratio Test and Conﬁdence Intervals 517
A.3.6 Akaike Information Criterion 518
References 519
Index 545
```

## quantitative-trading

Titel: Quantitative Trading: How to Build Your Own Algorithmic Trading Business
Seiten im PDF: 204

```text
Preface Acknowledgments
CHAPTER 1 The Whats, Whos, and Whys of Quantitative Trading 23
Who Can Become a Quantitative Trader? 24
The Business Case for Quantitative Trading 26
Scalability 27
Demand on Time 27
The Nonnecessity of Marketing 29
The Way Forward 30
CHAPTER 2 Fishing for Ideas 31
How to Identify a Strategy That Suits You 34
Your Working Hours 34
Your Programming Skills 35
Your Trading Capital 35
Your Goal 38
A Taste for Plausible Strategies and Their Pitfalls 39
How Does It Compare with a Benchmark and How Consistent Are Its Returns? 40
How Deep and Long Is the Drawdown? 43
How Will Transaction Costs Aﬀect the Strategy? 44
Does the Data Suﬀer from Survivorship Bias? 46
How Did the Performance of the Strategy Change over the Years? 46
Does the Strategy Suﬀer from Data-Snooping Bias? 47
Does the Strategy “Fly under the Radar" of Institutional Money Managers? 49
Summary 50
CHAPTER 3 Backtesting 53
Common Backtesting Platforms 54
Excel 54
MATLAB 54
TradeStation 57
High-End Backtesting Platforms 57
Finding and Using Historical Databases 58
Are the Data Split and Dividend Adjusted? 58
Are the Data Survivorship Bias Free? 62
Does Your Strategy Use High and Low Data? 64
Performance Measurement 65
Common Backtesting Pitfalls to Avoid 72
Look-Ahead Bias 73
Data-Snooping Bias 74
Transaction Costs 82
Strategy Reﬁnement 87
Summary 88
CHAPTER 4 Setting Up Your Business 91
Business Structure: Retail or Proprietary? 91
Choosing a Brokerage or Proprietary Trading Firm 93
Physical Infrastructure 97
Summary 99
CHAPTER 5 Execution Systems 101
What an Automated Trading System Can Do for You 101
Building a Semiautomated Trading System 103
Building a Fully Automated Trading System 106
Minimizing Transaction Costs 109
Testing Your System by Paper Trading 111
Why Does Actual Performance Diverge from Expectations? 112
Summary 114
CHAPTER 6 Money and Risk Management 117
Optimal Capital Allocation and Leverage 117
Risk Management 125
Psychological Preparedness 130
Summary 133
Appendix: A Simple Derivation of the Kelly Formula when Return Distribution Is Gaussian 134
CHAPTER 7 Special Topics in Quantitative Trading 137
Mean-Reverting versus Momentum Strategies 138
Regime Switching 141
Stationarity and Cointegration 148
Factor Models 155
What Is Your Exit Strategy? 162
Seasonal Trading Strategies 165
High-Frequency Trading Strategies 173
Is It Better to Have a High-Leverage versus a High-Beta Portfolio? 175
Summary 176
CHAPTER 8 Conclusion: Can Independent Traders Succeed? 179
Next Steps 183
Appendix A Quick Survey of MATLAB 185
Bibliography 191
About the Author 195
Index 197
```

## security-analysis

Titel: Security Analysis: Principles and Technique, Sixth Edition
Seiten im PDF: 818

```text
Foreword • by Warren E. Buffett Preface to the Sixth Edition | The Timeless Wisdom of Graham and Dodd • by Seth A. Klarman PREFACE TO THE SECOND EDITION PREFACE TO THE FIRST EDITION Introduction to the Sixth Edition | Benjamin Graham and Security Analysis: The Historical Backdrop • by James Grant
1 INTRODUCTION TO THE SECOND EDITION 73
PART I SURVEY AND APPROACH Introduction to Part I | The Essential Lessons by Roger Lowenstein 91
Graham and Dodd chapters:
1. THE SCOPE AND LIMITS OF SECURITY ANALYSIS. THE CONCEPT OF INTRINSIC VALUE 113
2. FUNDAMENTAL ELEMENTS IN THE PROBLEM OF ANALYSIS. QUANTITATIVE AND QUALITATIVE FACTORS 127
3. SOURCES OF INFORMATION 141
4. DISTINCTIONS BETWEEN INVESTMENT AND SPECULATION 152
5. CLASSIFICATION OF SECURITIES 164
PART II FIXED-VALUE INVESTMENTS Introduction to Part II | Unshackling Bonds • by Howard S. Marks 175
Graham and Dodd chapters:
6. THE SELECTION OF FIXED-VALUE INVESTMENTS 193
7. THE SELECTION OF FIXED-VALUE INVESTMENTS: SECOND AND THIRD PRINCIPLES 203
8. SPECIFIC STANDARDS FOR BOND INVESTMENT 221
9. SPECIFIC STANDARDS FOR BOND INVESTMENT (CONTINUED) (nur auf CD)
10. SPECIFIC STANDARDS FOR BOND INVESTMENT (CONTINUED) 232
11. SPECIFIC STANDARDS FOR BOND INVESTMENT (CONTINUED) (nur auf CD)
12. SPECIAL FACTORS IN THE ANALYSIS OF RAILROAD AND PUBLIC-UTILITY BONDS see accompanying CD
13. OTHER SPECIAL FACTORS IN BOND ANALYSIS (nur auf CD)
14. THE THEORY OF PREFERRED STOCKS (nur auf CD)
15. TECHNIQUE OF SELECTING PREFERRED STOCKS FOR INVESTMENT 242
16. INCOME BONDS AND GUARANTEED SECURITIES 254
17. GUARANTEED SECURITIES (CONTINUED) 267
18. PROTECTIVE COVENANTS AND REMEDIES OF SENIOR SECURITY HOLDERS 281
19. PROTECTIVE COVENANTS (CONTINUED) 294
20. PREFERRED-STOCK PROTECTIVE PROVISIONS. MAINTENANCE OF JUNIOR CAPITAL (nur auf CD)
21. SUPERVISION OF INVESTMENT HOLDINGS 304
PART III SENIOR SECURITIES WITH SPECULATIVE FEATURES Introduction to Part III | “Blood and Judgement” • by J. Ezra Merkin 317
Graham and Dodd chapters:
22. PRIVILEGED ISSUES 341
23. TECHNICAL CHARACTERISTICS OF PRIVILEGED SENIOR SECURITIES 351
24. TECHNICAL ASPECTS OF CONVERTIBLE ISSUES 365
25. SENIOR SECURITIES WITH WARRANTS. PARTICIPATING ISSUES. SWITCHING AND HEDGING (nur auf CD)
26. SENIOR SECURITIES OF QUESTIONABLE SAFETY 375
PART IV THEORY OF COMMON-STOCK INVESTMENT. THE DIVIDEND FACTOR Introduction to Part IV | Go with the Flow • by Bruce Berkowitz 391
Graham and Dodd chapters:
27. THE THEORY OF COMMON-STOCK INVESTMENT 400
28. NEWER CANONS OF COMMON-STOCK INVESTMENT 418
29. THE DIVIDEND FACTOR IN COMMON-STOCK ANALYSIS 428
30. STOCK DIVIDENDS (nur auf CD)
PART V ANALYSIS OF THE INCOME ACCOUNT. THE EARNINGS FACTOR IN COMMON-STOCK VALUATION Introduction to Part V | The Quest for Rational Investing by Glenn H. Greenberg 447
Graham and Dodd chapters:
31. ANALYSIS OF THE INCOME ACCOUNT 461
32. EXTRAORDINARY LOSSES AND OTHER SPECIAL ITEMS IN THE INCOME ACCOUNT 476
33. MISLEADING ARTIFICES IN THE INCOME ACCOUNT. EARNINGS OF SUBSIDIARIES 487
34. THE RELATION OF DEPRECIATION AND SIMILAR CHARGES TO EARNING POWER 505
35. PUBLIC-UTILITY DEPRECIATION POLICIES (nur auf CD)
36. AMORTIZATION CHARGES FROM THE INVESTOR’S STANDPOINT (nur auf CD)
37. SIGNIFICANCE OF THE EARNINGS RECORD 524
38. SPECIFIC REASONS FOR QUESTIONING OR REJECTING THE PAST RECORD 539
39. PRICE-EARNINGS RATIOS FOR COMMON STOCKS. ADJUSTMENTS FOR CHANGES IN CAPITALIZATION 548
40. CAPITALIZATION STRUCTURE 559
41. LOW-PRICED COMMON STOCKS. ANALYSIS OF THE SOURCE OF INCOME 572
PART VI BALANCE-SHEET ANALYSIS. IMPLICATIONS OF ASSET VALUES Introduction to Part VI | Deconstructing the Balance Sheet by Bruce Greenwald 587
Graham and Dodd chapters:
42. BALANCE-SHEET ANALYSIS. SIGNIFICANCE OF BOOK VALUE 600
43. SIGNIFICANCE OF THE CURRENT-ASSET VALUE 611
44. IMPLICATIONS OF LIQUIDATING VALUE. STOCKHOLDER-MANAGEMENT RELATIONSHIPS 627
45. BALANCE-SHEET ANALYSIS (CONCLUDED) 643
PART VII ADDITIONAL ASPECTS OF SECURITY ANALYSIS. DISCREPANCIES BETWEEN PRICE AND VALUE Introduction to Part VII | The Great Illusion of the Stock Market and the Future of Value Investing • by David Abrams 669
Graham and Dodd chapters:
46. STOCK-OPTION WARRANTS (nur auf CD)
47. COST OF FINANCING AND MANAGEMENT 685
48. SOME ASPECTS OF CORPORATE PYRAMIDING 696
49. COMPARATIVE ANALYSIS OF COMPANIES IN THE SAME FIELD 706
50. DISCREPANCIES BETWEEN PRICE AND VALUE 721
51. DISCREPANCIES BETWEEN PRICE AND VALUE (CONTINUED) 740
52. MARKET ANALYSIS AND SECURITY ANALYSIS 749
PART VIII GLOBAL VALUE INVESTING Globetrotting with Graham and Dodd • by Thomas A. Russo 763
APPENDIX (nur auf CD) About This Edition 777
Acknowledgments 779
About the Contributors 781
About the Authors 785
Index 787
```

## statistical-arbitrage

Titel: Statistical Arbitrage: Algorithmic Trading Insights and Techniques
Seiten im PDF: 257

```text
Preface Foreword Acknowledgments
CHAPTER 1 Monte Carlo or Bust 28
Beginning 28
Whither? And Allusions 31
CHAPTER 2 Statistical Arbitrage 36
Introduction 36
Noise Models 37
Reverse Bets 38
Multiple Bets 38
Rule Calibration 39
Spread Margins for Trade Rules 43
Popcorn Process 45
Identifying Pairs 47
Reﬁning Pair Selection 48
Event Analysis 49
Correlation Search in the Twenty-First Century 53
Portfolio Conﬁguration and Risk Control 53
Exposure to Market Factors 56
Market Impact 57
Risk Control Using Event Correlations 58
Dynamics and Calibration 59
Evolutionary Operation: Single Parameter Illustration 61
CHAPTER 3 Structural Models 64
Introduction 64
Formal Forecast Functions 66
Exponentially Weighted Moving Average 67
Classical Time Series Models 74
Autoregression and Cointegration 74
Dynamic Linear Model 76
Volatility Modeling 77
Pattern Finding Techniques 78
Fractal Analysis 79
Which Return? 79
A Factor Model 80
Factor Analysis 81
Defactored Returns 82
Prediction Model 84
Stochastic Resonance 85
Practical Matters 86
Doubling: A Deeper Perspective 88
Factor Analysis Primer 90
Prediction Model for Defactored Returns 92
CHAPTER 4 Law of Reversion 94
Introduction 94
Model and Result 95
The 75 percent Rule 95
Proof of the 75 percent Rule 96
Analytic Proof of the 75 percent Rule 98
Discrete Counter 100
Generalizations 100
Inhomogeneous Variances 101
Volatility Bursts 102
Numerical Illustration 103
First-Order Serial Correlation 104
Analytic Proof 106
Examples 109
Nonconstant Distributions 109
Applicability of the Result 111
Application to U.S. Bond Futures 112
Summary 114
Appendix 4.1: Looking Several Days Ahead 114
CHAPTER 5 Gauss Is Not the God of Reversion 118
Introduction 118
Camels and Dromedaries 119
Dry River Flow 122
Some Bells Clang 125
CHAPTER 6 Interstock Volatility 126
Introduction 126
Theoretical Explanation 130
Theory versus Practice 132
Finish the Theory 132
Finish the Examples 133
Primer on Measuring Spread Volatility 135
CHAPTER 7 Quantifying Reversion Opportunities 140
Introduction 140
Reversion in a Stationary Random Process 141
Frequency of Reversionary Moves 144
Amount of Reversion 145
Movements from Quantiles Other Than the Median 162
Nonstationary Processes: Inhomogeneous Variance 163
Sequentially Structured Variances 163
Sequentially Unstructured Variances 164
Serial Correlation 165
Appendix 7.1: Details of the Lognormal Case in Example 6 166
CHAPTER 8 Nobel Difﬁculties 168
Introduction 168
Event Risk 169
Will Narrowing Spreads Guarantee Proﬁts? 171
Rise of a New Risk Factor 172
Redemption Tension 175
Supercharged Destruction 177
The Story of Regulation Fair Disclosure (FD) 177
Correlation During Loss Episodes 178
CHAPTER 9 Trinity Troubles 182
Introduction 182
Decimalization 183
European Experience 184
Advocating the Devil 185
Stat. Arb. Arbed Away 186
Competition 187
Institutional Investors 190
Volatility Is the Key 190
Interest Rates and Volatility 192
Temporal Considerations 193
Truth in Fiction 201
A Litany of Bad Behavior 201
A Perspective on 2003 205
Realities of Structural Change 206
Recap 207
CHAPTER 10 Arise Black Boxes 210
Introduction 210
Modeling Expected Transaction Volume and Market Impact 212
Dynamic Updating 215
More Black Boxes 216
Market Deﬂation 216
CHAPTER 11 Statistical Arbitrage Rising 218
Catastrophe Process 221
Catastrophic Forecasts 225
Trend Change Identiﬁcation 227
Using the Cuscore to Identify a Catastrophe 229
Is It Over? 231
Catastrophe Theoretic Interpretation 232
Implications for Risk Management 236
Sign Off 238
Appendix 11.1: Understanding the Cuscore 238
Bibliography 250
Index 252
```

## study-guide-for-technical-analysis-explained-fifth-edition-martin-j

Titel: Study Guide for Technical Analysis Explained, Fifth Edition
Seiten im PDF: 225

```text
How to Use This Study Guide
1 1 The Definition and Interaction of Trends 8
2 Financial Markets and the Business Cycle 14
3 Dow Theory 20
4 Typical Parameters for Intermediate Trends 26
5 How to Identify Support and Resistance Zones 32
6 Trendlines 38
7 Basic Characteristics of Volume 46
8 Classic Price Patterns 54
9 Smaller Price Patterns and Gaps 64
10 Oneand Two-Bar Price Patterns 70
11 Moving Averages 76
12 Envelopes and Bollinger Bands 82
13 Momentum I: Basic Principles 88
14 Momentum II: Individual Indicators 96
15 Momentum III: Individual Indicators 102
16 Candlestick Charting 112
17 Point and Figure Charting 120
18 Miscellaneous Techniques for Determining Trends 124
19 The Concept of Relative Strength 132
21 Price: The Major Averages 138
22 Price: Sector Rotation 144
23 Time: Analyzing Secular Trends for Stocks, Bonds, and Commodities 150
24 Time: Cycles and Seasonal Patterns 156
25 Practical Identification of Cycles 162
26 Volume II: Volume Indicators 166
27 Market Breadth 174
28 Indicators and Relationships That Measure Confidence 180
29 The Importance of Sentiment 186
30 Integrating Contrary Opinion and Technical Analysis 192
31 Why Interest Rates Affect the Stock Market 198
32 Using Technical Analysis to Select Individual Stocks 202
33 Technical Analysis of International Stock Markets 208
34 Automated Trading Systems 214
Index 219
```

## the-daily-trading-coach

Titel: The Daily Trading Coach: 101 Lessons for Becoming Your Own Trading Psychologist
Seiten im PDF: 370

```text
Preface Acknowledgments Introduction 21
CHAPTER 1 Change: The Process and the Practice 23
Lesson 1: Draw on Emotion to Become a Change Agent 24
Lesson 2: Psychological Visibility and Your Relationship with Your Trading Coach 27
Lesson 3: Make Friends with Your Weakness 29
Lesson 4: Change Your Environment, Change Yourself 31
Lesson 5: Transform Emotion by Trace-Formation 34
Lesson 6: Find the Right Mirrors 37
Lesson 7: Change Our Focus 40
Lesson 8: Create Scripts for Life Change 43
Lesson 9: How to Build Your Self-Conﬁdence 45
Lesson 10: Five Best Practices for Eﬀecting and Sustaining Change 49
Resources 52
CHAPTER 2 Stress and Distress: Creative Coping for Traders 53
Lesson 11: Understanding Stress 53
Lesson 12: Antidotes for Toxic Trading Assumptions 57
Lesson 13: What Causes the Distress That Interferes with Trading Decisions? 60
Lesson 14: Keep a Psychological Journal 63
Lesson 15: Pressing: When You Try Too Hard to Make Money 65
Lesson 16: When You’re Ready to Hang It Up 68
Lesson 17: What to Do When Fear Takes Over 71
Lesson 18: Performance Anxiety: The Most Common Trading Problem 74
Lesson 19: Square Pegs and Round Holes 78
Lesson 20: Volatility of Markets and Volatility of Mood 81
Resources 84
CHAPTER 3 Psychological Well-Being: Enhancing Trading Experience 87
Lesson 21: The Importance of Feeling Good 87
Lesson 22: Build Your Happiness 91
Lesson 23: Get into the Zone 93
Lesson 24: Trade with Energy 97
Lesson 25: Intention and Greatness: Exercise the Brain through Play 99
Lesson 26: Cultivate the Quiet Mind 103
Lesson 27: Build Emotional Resilience 106
Lesson 28: Integrity and Doing the Right Thing 109
Lesson 29: Maximize Conﬁdence and Stay with Your Trades 111
Lesson 30: Coping—Turn Stress into Well-Being 115
Resources 117
CHAPTER 4 Steps toward Self-Improvement: The Coaching Process 119
Lesson 31: Self-Monitor by Keeping a Trading Journal 119
Lesson 32: Recognize Your Patterns 123
Lesson 33: Establish Costs and Beneﬁts to Patterns 126
Lesson 34: Set Eﬀective Goals 129
Lesson 35: Build on Your Best: Maintain a Solution Focus 131
Lesson 36: Disrupt Old Problem Patterns 134
Lesson 37: Build Your Consistency by Becoming Rule-Governed 138
Lesson 38: Relapse and Repetition 141
Lesson 39: Create a Safe Environment for Change 143
Lesson 40: Use Imagery to Advance the Change Process 146
Resources 150
CHAPTER 5 Breaking Old Patterns: Psychodynamic Frameworks for Self-Coaching 151
Lesson 41: Psychodynamics: Escape the Gravity of Past Relationships 152
Lesson 42: Crystallize Our Repetitive Patterns 155
Lesson 43: Challenge Our Defenses 158
Lesson 44: Once Again, with Feeling: Get Distance from Your Problem Patterns 161
Lesson 45: Make the Most Out of Your Coaching Relationship 164
Lesson 46: Find Positive Trading Relationships 167
Lesson 47: Tolerate Discomfort 170
Lesson 48: Master Transference 173
Lesson 49: The Power of Discrepancy 176
Lesson 50: Working Through 178
Resources 181
CHAPTER 6 Remapping the Mind: Cognitive Approaches to Self-Coaching 183
Lesson 51: Schemas of the Mind 184
Lesson 52: Use Feeling to Understand Your Thinking 187
Lesson 53: Learn from Your Worst Trades 190
Lesson 54: Use a Journal to Restructure Our Thinking 192
Lesson 55: Disrupt Negative Thought Patterns 196
Lesson 56: Reframe Negative Thought Patterns 199
Lesson 57: Use Intensive Guided Imagery to Change Thought Patterns 202
Lesson 58: Challenge Negative Thought Patterns with the Cognitive Journal 205
Lesson 59: Conduct Cognitive Experiments to Create Change 208
Lesson 60: Build Positive Thinking 210
Resources 213
CHAPTER 7 Learning New Action Patterns: Behavioral Approaches to Self-Coaching 215
Lesson 61: Understand Your Contingencies 216
Lesson 62: Identify Subtle Contingencies 219
Lesson 63: Harness the Power of Social Learning 221
Lesson 64: Shape Your Trading Behaviors 224
Lesson 65: The Conditioning of Markets 227
Lesson 66: The Power of Incompatibility 231
Lesson 67: Build on Positive Associations 234
Lesson 68: Exposure: A Powerful and Flexible Behavioral Method 237
Lesson 69: Extend Exposure Work to Build Skills 240
Lesson 70: A Behavioral Framework for Dealing with Worry 243
Resources 246
CHAPTER 8 Coaching Your Trading Business 247
Lesson 71: The Importance of Startup Capital 247
Lesson 72: Plan Your Trading Business 251
Lesson 73: Diversify Your Trading Business 253
Lesson 74: Track Your Trading Results 256
Lesson 75: Advanced Scorekeeping for Your Trading Business 260
Lesson 76: Track the Correlations of Your Returns 264
Lesson 77: Calibrate Your Risk and Reward 268
Lesson 78: The Importance of Execution in Trading 270
Lesson 79: Think in Themes—Generating Good Trading Ideas 274
Lesson 80: Manage the Trade 277
Resources 279
CHAPTER 9 Lessons from Trading Professionals: Resources and Perspectives on Self-Coaching 281
Lesson 81: Leverage Core Competencies and Cultivate Creativity 281
Lesson 82: I Alone Am Responsible 284
Lesson 83: Cultivate Self-Awareness 291
Lesson 84: Mentor Yourself for Success 295
Lesson 85: Keep Detailed Records 299
Lesson 86: Learn to Be Fallible 303
Lesson 87: The Power of Research 306
Lesson 88: Attitudes and Goals, the Building Blocks of Success 310
Lesson 89: A View from the Trading Firms 315
Lesson 90: Use Data to Improve Trading Performance 320
Resources 325
CHAPTER 10 Looking for the Edge: Finding Historical Patterns in Markets 327
Lesson 91: Use Historical Patterns in Trading 328
Lesson 92: Frame Good Hypotheses with the Right Data 330
Lesson 93: Excel Basics 333
Lesson 94: Visualize Your Data 337
Lesson 95: Create Your Independent and Dependent Variables 340
Lesson 96: Conduct Your Historical Investigations 344
Lesson 97: Code the Data 347
Lesson 98: Examine Context 349
Lesson 99: Filter Data 352
Lesson 100: Make Use of Your Findings 354
Resources 356
CONCLUSION 359
Lesson 101: Find Your Path 359
For More on Self-Coaching 361
About the Author 363
Index 365
```

## the-kelly-capital-growth-investment-criterion

Titel: The Kelly Capital Growth Investment Criterion: Theory and Practice
Seiten im PDF: 883

```text
Part I: The Early Ideas and Contributions
1. Introduction to the Early Ideas and Contributions 30
2. Exposition of a New Theory on the Measurement of Risk (D. Bernoulli) 38
3. A New Interpretation of Information Rate (J. R. Kelly, Jr.)
4. Criteria for Choice among Risky Ventures (H. A. Latane)
5. Optimal Gambling Systems for Favorable Games (L. Breiman)
6. Optimal Gambling Systems for Favorable Games (E. O. Thorp) 88
7. Portfolio Choice and the Kelly Criterion (E. O. Thorp) 108
8. Optimal Investment and Consumption Strategies under Risk for a Class of Utility Functions (N. H. Hakansson) 118
9. On Optimal Myopic Portfolio Policies, with and without Serial Correlation of Yields (N. H. Hakansson) 140
10. Evidence on the "Growth-Optimum-Model" (R. Roll) 152
Part II: Classic Papers and Theories
11. Introduction to the Classic Papers and Theories 170
12. Competitive Optimality of Logarithmic Investment (R. M. Bell and T. M. Cover) 174
13. A Bound on the Financial Value of Information (A. R. Barron and T. M. Cover) 180
14. Asymptotic Optimality and Asymptotic Equipartition Properties of Log-Optimum Investment (P. H. Algoet and T. M. Cover) 184
15. Universal Portfolios (T. M. Cover)
16. The Cost of Achieving the Best Portfolio in Hindsight (E. Ordentlich and T. M. Cover)
17. Optimal Strategies for Repeated Games (M. Finkelstein and R. Whitley)
18. The Effect of Errors in Means, Variances and Co-Variances on Optimal Portfolio Choice (V. K. Chopra and W. T. Ziemba)
19. Time to Wealth Goals in Capital Accumulation (L. C. MacLean, W. T. Ziemba, and Y. Li)
20. Survival and Evolutionary Stability of the Kelly Rule (I. V. Evstigneev, T. Hens, and K. R. Schenk-Hoppe)
21. Application of the Kelly Criterion to Ornstein-Uhlenbeck Processes (Y. Lv and B. K. Meister)
Part III: The Relationship of Kelly Optimization to Asset Allocation
22. Introduction to the Relationship of Kelly Optimization to Asset Allocation
23. Survival and Growth with a Liability: Optimal Portfolio Strategies in Continuous Time (S. Browne)
24. Growth versus Security in Dynamic Investment Analysis (L. C. MacLean, W. T. Ziemba, and G. Blazenko)
25. Capital Growth with Security (L. C. MacLean, R. Sanegre, Y. Zhao, and W. T. Ziemba)
26. Risk-Constrained Dynamic Active Portfolio Management (S. Browne)
27. Fractional Kelly Strategies for Benchmark Asset Management (M. Davis and S. Lleo)
28. A Benchmark Approach to Investing and Pricing (E. Platen)
29. Growing Wealth with Fixed-Mix Strategies (M. A. H. Dempster, I. V. Evstigneev, and K. R. Schenk-Hoppe)
Part IV: Critics and Assessing the Good and Bad Properties of Kelly
30. Introduction to the Good and Bad Properties of Kelly
31. Lifetime Portfolio Selection by Dynamic Stochastic Programming (P. A. Samuelson)
32. Models of Optimal Capital Accumulation and Portfolio Selection and the Capital Growth Criterion (W. T. Ziemba and R. G. Vickson)
33. The "Fallacy" of Maximizing the Geometric Mean in Long Sequences of Investing or Gambling (P. A. Samuelson)
34. Why We Should Not Make Mean Log of Wealth Big Though Years to Act Are Long (P. A. Samuelson)
35. Investment for the Long Run: New Evidence for an Old Rule (H. M. Markowitz)
36. Understanding the Kelly Criterion (E. O. Thorp)
37. Concave Utilities Are Distinguished by Their Optimal Strategies (E. O. Thorp and R. Whitley) 554
38. Medium Term Simulations of the Full Kelly and Fractional Kelly Investment Strategies (L. C. MacLean, E. O. Thorp, Y. Zhao, and W. T. Ziemba) 572
39. Good and Bad Properties of the Kelly Criterion (L. C. MacLean, E. O. Thorp, and W. T. Ziemba) 592
Part V: Utility Foundations
40. Introduction to the Utility Foundations of Kelly 604
41. Capital Growth Theory (N. H. Hakansson and W. T. Ziemba) 606
42. A Preference Foundation for Log Mean-Variance Criteria in Portfolio Choice Problems (D. G. Luenberger) 628
43. Portfolio Choice with Endogenous Utility: A Large Deviations Approach (M. Stutzer) 648
44. On Growth-Optimality vs. Security against Underperformance (M. Stutzer)
Part VI: Evidence of the Use of Kelly Type Strategies by the Great Investors and Others
45. Introduction to the Evidence of the Use of Kelly Type Strategies by the Great Investors and Others
46. Efficiency of the Market for Racetrack Betting (D. B. Hausch, W. T. Ziemba, and M. E. Rubinstein)
47. Transactions Costs, Extent of Inefficiencies, Entries and Multiple Wagers in a Racetrack Betting Model (D. B. Hausch and W. T. Ziemba)
48. The Dr. Z Betting System in England (W. T. Ziemba and D. B. Hausch)
49. A Half Century of Returns on Levered and Unlevered Portfolios of Stocks, Bonds and Bills, with and without Small Stocks (R. R. Grauer and N. H. Hakansson)
50. A Dynamic Portfolio of Investment Strategies: Applying Capital Growth with Drawdown Penalties (J. M. Mulvey, M. Bilgili, and T. M. Vural)
51. Intertemporal Surplus Management (M. Rudolf and W. T. Ziemba)
52. The Symmetric Downside-Risk Sharpe Ratio and the Evaluation of Great Investors and Speculators (W. T. Ziemba)
53. Postscript: The Renaissance Medallion Fund (R. E. S. Ziemba and W. T. Ziemba)
54. The Kelly Criterion in Blackjack Sports Betting and the Stock Market (E. O. Thorp)
Bibliography
Author Index
Subject Index
```

## the-new-trading-for-a-living-pdf

Titel: The New Trading for a Living
Seiten im PDF: 377

```text
Preface
Introduction
1. Trading—The Last Frontier 10
2. Psychology Is the Key 12
3. The Odds against You 15
PART 1: Individual Psychology 21
4. Why Trade? 21
5. Reality versus Fantasy 22
6. Self-Destructiveness 31
7. Trading Psychology 35
8. Trading Lessons from AA 37
9. Losers Anonymous 41
10. Winners and Losers 46
PART 2: Mass Psychology 51
11. What Is Price? 51
12. What Is the Market? 53
13. The Trading Scene 57
14. The Market Crowd and You 62
15. Psychology of Trends 67
16. Managing versus Forecasting 71
PART 3: Classical Chart Analysis 75
17. Charting 76
18. Support and Resistance 83
19. Trends and Trading Ranges 91
20. Kangaroo Tails 98
PART 4: Computerized Technical Analysis 103
21. Computers in Trading 103
22. Moving Averages 110
23. Moving Average Convergence-Divergence: MACD Lines and MACD-Histogram 118
24. The Directional System 131
25. Oscillators 138
26. Stochastic 140
27. Relative Strength Index 145
PART 5: Volume and Time 150
28. Volume 150
29. Volume-Based Indicators 156
30. Force Index 162
31. Open Interest 169
32. Time 174
33. Trading Timeframes 180
PART 6: General Market Indicators 189
34. The New High–New Low Index 189
35. Stocks above 50-Day MA 196
36. Other Stock Market Indicators 198
37. Consensus and Commitment Indicators 201
PART 7: Trading Systems 209
38. System Testing, Paper Trading, and the Three Key Demands for Every Trade 211
39. Triple Screen Trading System 216
40. The Impulse System 245
41. Channel Trading Systems 250
PART 8: Trading Vehicles 260
42. Stocks 262
43. ETFs 264
44. Options 267
45. CFDs 276
46. Futures 278
47. Forex 287
PART 9: Risk Management 291
48. Emotions and Probabilities 291
49. The Two Main Rules of Risk Control 297
50. The Two Percent Rule 299
51. The Six Percent Rule 305
52. A Comeback from a Drawdown 309
PART 10: Practical Details 314
53. How to Set Profit Targets: “Enough” Is the Power Word 314
54. How to Set Stops: Say No to Wishful Thinking 319
55. Is This an A-Trade? 327
56. Scanning for Possible Trades 333
PART 11: Good Record-Keeping
57. Your Daily Homework 338
58. Creating and Scoring Trade Plans 342
59. Trade Journal 349
CONCLUSION: A Journey without an End: How to Continue
Learning
```

## the-richard-d-wyckoff-method-of-trading-and-investing-in-stocks-pdf

Titel: The Richard D. Wyckoff Method of Trading and Investing in Stocks
Seiten im PDF: 405

```text
Section 1M Foreword 7
Section 2M Basic Law 9
Section 3M Judging the Market by Its Own Action 13
Section 4M Forms of Charts 17
Section 5M Buying and Selling Waves 44
Section 6M Chart Records 47
Section 7M Determining the Trend of the Market - Composite Averages 51
Section 8M Comparing Strength and Weakness - Group Averages 86
Section 9M How a Campaign is Conducted - Individual Chart Studies - Part I 111
Section 10M How the Operator's Intentions may be Detected - Chart Studies II 121
Section 11M Figure Charts - Individual Chart Studies - Part III 134
Section 12M Figure Chart Studies - Individual Stocks - Part IV 147
Section 13M Figure Charts - N. Y. Times Average - Chart Studies Part V 156
Section 14M Market Technique - Volume Studies 166
Section 15M Significance of Trend Lines 180
Section 16M Vertical Line Charts - Chart Studies Part VI 201
Section 17M Vertical Line Charts - Chart Studies Part VII 235
Section 18M Selecting the Best Stocks - Position Sheet - Barometer 261
Section 19M How to Determine the Position of an Individual Stock 281
Section 20M Buying and Selling Tests 295
Section 21M Refinements 302
Section 22M The Wave Chart 312
Section 23M Stop Orders 352
Section 24M General Instructions - Cautionary Suggestions 369
Section 25M Market Philosophy - Cautionary Suggestions (Cont.) 387
Addenda
```

## the-three-skills-of-top-trading

Titel: The Three Skills of Top Trading
Seiten im PDF: 303

```text
Preface Acknowledgments About the Author
PART ONE Systems Building and Behavioral Finance 20
CHAPTER 1 Systems Building for the Three Skills of Top Trading 22
CHAPTER 2 Behavioral Finance 52
CHAPTER 3 The Life Cycle Model of Crowd Behavior 74
PART TWO Pattern Recognition and Discretionary Trading 106
CHAPTER 4 Wyckoff: The Man, the Method, the Mystique 108
CHAPTER 5 The Basic Elements of Charting for the Wyckoff Method 118
CHAPTER 6 The Wyckoff Method of Technical Analysis and Speculation 150
CHAPTER 7 Anatomy of a Trade 180
PART THREE Mental State Management 192
CHAPTER 8 Trader Psychology and Mental Discipline 194
CHAPTER 9 The Composite Man 220
CHAPTER 10 Putting It All Together: Ten Principles for a Trader to Live By 254
Notes 284
Recommended Reading 288
Bibliography 292
Index 296
```

## trade-your-way-to-financial-freedom-van-k-tharp-c8eb492bdcb0cbf6cc9b2bc4d6e00976-anna-s-archive-pdf

Titel: Trade Your Way to Financial Freedom
Seiten im PDF: 183

```text
TRADE YOUR WAY TO FINANCIAL FREEDOM VAN K. THARP Foreword by David Mob& Sr. Acknowledgements Preface
PART ONE THE MOST IMPORTANT FACTOR IN YOUR SUCCESS: YOU! The Legend of the Holy Grail 12
The Holy Grail Metaphor 14
What’s Really Important to Trading 15
Modeling Market Geniuses 16
Summary 18
chapter 2 Judgmental Biases: Why Mastering the Markets Is So Difficult for Most People 19
Biases That Affect Trading System Development 20
Biases That Affect How You Test Trading Systems 28
Biases That Affect How You Trade Your System 30
Summary 31
Chapter 3 Setting Your Objectives 33
Designing Objectives Is a Major Part of Your System Work 34
Tom Basso on Objectives 4 8 Setting Your Own Objectives 39
PART TWO: CONCEPTUALIZATION OF YOUR SYSTEM
Chapter 4 Steps to Developing a System 41
1. Take an Inventory 41
2. Develop an Open Mind and Gather Market Information 42
3. Determine Your Objectives 44
4. Determine Your Time Frame for Trading 44
5. Determine the Best Historical Moves in That Time Frame and Notice What Those Moves Have in Common 45
6. What’s the Concept behind Those Moves and How Can You Objectively Measure Your Concept? 46
7. Add Your Stops and Transaction Costs 47
8. Add Your Profit-Exits and Determine Your Expectancy 48
9. Look for Huge Reward Trades 48
10. Optimize with Position Sizing 49
11. Determine How You Can Improve Your System 50
12. Worst-Case Scenari-Mental Planning 50
Chapter 5 Selecting a Concept That Works 52
Trend Following 52
Fundamental Analysis 54
Seasonal Tendencies 56
Spreading 60
Arbitrage 62
Neural Networks 66
There’s am Order to the Universe 71
Summary of Key Points 74
Chapter 6 Understanding Expectancy and Other Keys to Trading Success 76
The Six Keys to Investment Success 76
The Snow Fight Metaphor 78
Looking at Expectancy under a Magnifying Glass 80
Expectancy and R Multiples 82
Expectancy Applied to the Market 85
Using Expectancy to Evaluate Different Systems 87
A Review of How to Use Expectancy 90
PART THREE: UNDERSTANDING THE KEY PARTS OF YOUR SYSTEM
Chapter 7 Using Setups 93
The Four Phases of Entry 94
Setups for Stalking the Market 97
Filters versus Setups 100
Setups Used by Well-Known Systems 103
Summary of Setups 109
Chapter 8 Entry or Market Timing 110
Trying to Beat Random Entry 111
Common Entry Techniques 112
Designing Your Own Entry Signal 120
An Evaluation of Entry Used in Some Common Systems 122
Summary 125
Chapter 9 Know When to Fold ‘Em: How to Protect Your Capital 127
What Your Stop Does 128
Using a Stop That Makes Sense 132
Summary: Preserving Capital 134
Stops Used by Common Systems 135
Chapter 10 How to Take Profits 138
Purpose behind Profit-Taking Exits 138
Just Using Your Stop and a Profit Objective 142
Simplicity and Multiple Exits 142
What to Avoid 143
Summary 144
Exits Used by Common Systems 144
Chapter 11 The Opportunity and Cost Factors 146
Several Approaches to Take 146
Factoring in Opportunity 147
The Cost of Trading Opportunity 148
Summary 150
Chapter 12 What Do You Mean Position Sizing? I Only Have $10,000 in My Account! 151
Position-Sizing Strategies 153
Model 1: One Unit per Fixed Amount of Money 154
Model 2: Equal Value Units for Stock Traders 156
Model 3: The Percent Risk Model 157
Model 4: The Percent Volatility Model 159
The Models Summarized 160
Examples of the Impact of Position Sizing 161
Summary 164
Position Sizing Used by Other Systems 164
Chapter 13 Conclusion! 168
APPENDICES
Appendix I: Recommended Readings 174
Appendix II: Key Words Defined 175
Index 179
```

## trades-about-to-happen

Titel: Trades About to Happen: A Modern Adaptation of the Wyckoff Method
Seiten im PDF: 206

```text
Foreword Acknowledgments INTRODUCTION 11
CHAPTER 1 Where to Find Trades 16
An Overview
CHAPTER 2 Drawing Lines 19
CHAPTER 3 The Story of the Lines 34
CHAPTER 4 The Logic of Reading Bar Charts 54
CHAPTER 5 Springs 79
CHAPTER 6 Upthrusts 101
CHAPTER 7 Absorption 112
CHAPTER 8 Chart Studies 121
CHAPTER 9 Tape Reading Part I 130
CHAPTER 10 Tape Reading Part II 166
CHAPTER 11 Point & Figure and Renko 182
About the Author 202
Index 203
```

## trading-and-investing-for-beginners

Titel: Trading and Investing for Beginners
Seiten im PDF: 534

```text
INTRODUCTION
PART 1. FINANCIAL LITERACY AS THE FIRST STEP TO INVESTING
FINANCIAL LITERACY BASICS 29
Train your mind 29
Assets and liabilities 30
Credit and Interest 32
Good and bad debt 33
Inflation 35
Direct and indirect taxes 36
Simple and compound interest 38
INCOME 42
Active and passive income 43
Guide to creating your own source of passive income 44
EXPENSES 48
Good and bad expenses 48
Fixed, variable and superfluous expenses 49
SAVING 52
How to reduce expenses 53
How to increase income 55
Emergency fund 56
Financial statement analysis 57
Budgets 60
INVESTMENT 60
Determining your investor profile 64
PROTECTION 68
Asset and civil liability insurance 68
How to avoid possible scams 70
PART 2. TRADING IN FINANCIAL MARKET: THE BASICS
Types of markets 77
FINANCIAL THEORIES 80
The Efficient Market Hypothesis (EMH) 80
Behavioral Finance (BF) Theory 82
The Adaptive Market Hypothesis (AMH) 84
MAIN FINANCIAL INVESTMENT PRODUCTS 88
Fixed income 88
Variable income
Investment funds 92
Derivatives 93
Stock market indexes 98
Foreign exchange 100
Cryptocurrencies 104
Raw materials 106
TYPES OF PARTICIPANTS 108
Hedgers 108
Speculators 109
Other types of participants 110
HOW PRICES ARE FORMED 115
The price discovery process 116
The electronic trading system 117
Randomness or Determinism 118
PART 3. TRADING AND INVESTING USING COMMON SENSE
How can you make money in the financial markets? 122
Difference between trading and investing 124
DIFFERENT TYPES OF ANALYSIS FOR TRADING 127
Technical Analysis 127
Fundamental Analysis 132
Quantitative Analysis 139
FUNDAMENTAL CONCEPTS 145
Time frames 145
Long and short positions 148
Types of trading 150
Strategies 152
Orders 154
Fluctuation units 158
BID/ASK, Spread, Liquidity, Volume and Slippage 160
Volatility 163
Leverage 165
High impact news 166
Trading hours 169
Fees 172
The auction process 175
LEARNING PROCESS 178
Stage 1. Unconscious Incompetence 179
Stage 2. Conscious incompetence 180
Stage 3. Conscious Competence 181
Stage 4. Unconscious Competence 182
PART 4. TECHNICAL ANALYSIS FAST TRACK 185
Why Technical Analysis?
The origin of Technical Analysis 186
High-level Technical Analysis 188
CHARTS 193
Line charts 193
Bar charts 195
Candlestick charts 196
Linear and logarithmic scales 198
TECHNICAL ANALYSIS BASICS
How the markets move
The price cycle 202
Trends 205
Ranges 207
Drawing trend lines 210
PRICE ACTION 221
Candlestick Patterns 222
Pivots, movements and trends 231
Trend analysis 241
Continuation and change of trend 247
Types of strategies 251
Entry triggers 263
PRICE AND VOLUME 272
VSA basics 273
The law of effort vs result 274
Signs of strength and weakness 288
WYCKOFF METHOD 306
The 3 fundamental laws 307
Accumulation and distribution processes 312
Events and phases of the structures 315
Trading zones 327
Wyckoff vs VSA 330
Simplified Wyckoff strategy 332
VOLUME PROFILE AND ORDER FLOW 336
PART 5. RISK MANAGEMENT 342
CAPITAL MANAGEMENT 345
Position size 346
Risk/Reward Ratio 348
Mathematical expectation 348
Drawdown 351
Trading limits 355
TYPES OF MONEY MANAGEMENT 359
Martingale 359
Exponential model 365
Linear model 367
MANAGING THE TRADE 371
Advanced use of Stop Loss 371
Management methods 380
Tips on position management 389
PORTFOLIO MANAGEMENT 395
Diversification 395
Rebalancing 398
PART 6. EMOTIONAL MANAGEMENT 401
THE CORE OF YOUR BELIEFS 404
Think in probabilities 404
Accepting risk 405
Taking responsibility 407
NEGATIVE EMOTIONS 410
Fear 410
Greed 411
Revenge 412
Hope 413
Overconfidence 414
TRAITS THAT WILL IMPROVE YOUR TRADING 416
Confidence 416
Experience 417
Discipline 418
Independence 418
Open mind 419
Passion 419
Patience 420
MAIN COGNITIVE BIASES
Overconfidence
Authority bias and social proof 424
Sunk Cost Fallacy, Status Quo and Loss Aversion 425
Gambler's fallacy. 425
PART 7. BUSINESS MANAGEMENT 428
TRADING PLAN 430
1. Contingency management 430
2. Defining the strategy 432
3. Choosing your markets 434
4. Determine the risk parameters 435
5. Planning routine 435
TRADING JOURNAL 438
Pre-evaluation 439
Basic data which must be recorded 439
Post-evaluation 440
PERIODIC REVIEW 443
Measuring performance 444
PART 8. FROM THEORY TO PRACTICE 451
TRADING DESKTOP 453
OPENING AN ACCOUNT WITH A BROKER 457
TRADING PLATFORMS 461
Preparing the chart 462
DEMO TRADING 471
TRADING WITH REAL MONEY 474
WHERE AND HOW TO LOOK FOR IDEAS 477
Scanners 478
Insiders 481
Professional manager portfolios 482
Options market 484
The trading community 487
CREATING A WATCHLIST
Organization by lists
Organization by labels 491
Recommended resources 496
ACKNOWLEDGEMENTS
ABOUT THE AUTHOR 511
BOOKS BY THE AUTHOR 512
Bibliography
```

## trading-psychology-2

Titel: Trading Psychology 2.0: From Best Practices to Best Processes
Seiten im PDF: 451

```text
Preface Introduction Prelude
CHAPTER 1 Best Process #1: Adapting to Change 21
CHAPTER 2 Best Process #2: Building on Strengths 115
CHAPTER 3 Best Process #3: Cultivating Creativity 219
CHAPTER 4 Best Process #4: Developing and Integrating Best Practices 297
Conclusion: From Best Practices to Best Processes 431
Postscript 435
References 437
About the Author 443
Index 445
```

## volatility-trading

Titel: Volatility Trading, Second Edition
Seiten im PDF: 298

```text
Acknowledgments Introduction to the Second Edition
CHAPTER 1 Option Pricing 20
The Black-Scholes-Merton Model 20
Modeling Assumptions 26
Conclusion 30
Summary 30
CHAPTER 2 Volatility Measurement 32
Deﬁning and Measuring Volatility 32
Deﬁnition of Volatility 33
Alternative Volatility Estimators 39
Using Higher-Frequency Data 48
Summary 52
CHAPTER 3 Stylized Facts about Returns and Volatility 53
Deﬁnition of a Stylized Fact 53
Volatility Is Not Constant 54
Characteristics of the Return Distribution 58
Volume and Volatility 61
Distribution of Volatility 63
Summary 64
CHAPTER 4 Volatility Forecasting 66
Absence of Transaction Costs 67
Perfect Information Flow 67
Agreement about the Price Implications of Information 67
Maximum Likelihood Estimation 71
Volatility Forecasting Using Fundamental Information 77
The Variance Premium 79
Summary 82
CHAPTER 5 Implied Volatility Dynamics 83
Volatility Level Dynamics 86
The Smile and the Underlying 96
Smile Dynamics 98
Term Structure Dynamics 106
Summary 107
CHAPTER 6 Hedging 108
Ad Hoc Hedging Methods 110
Utility-Based Methods 111
Estimation of Transaction Costs 124
Aggregation of Options on Different Underlyings 128
Summary 130
CHAPTER 7 Distribution of Hedged Option Positions 131
Discrete Hedging and Path Dependency 131
Volatility Dependency 137
Summary 143
CHAPTER 8 Money Management 144
Ad Hoc Sizing Schemes 144
The Kelly Criterion 146
Time for Kelly to Dominate 156
Effect of Parameter Mis-Estimation 157
What is Bankroll? 159
Alternatives to Kelly 161
Summary 174
CHAPTER 9 Trade Evaluation 176
General Planning Procedures 177
Risk-Adjusted Performance Measures 184
Setting Goals 191
Persistence of Performance 193
Relative Persistence 193
Summary 197
CHAPTER10 Psychology 199
Self-Attribution Bias 203
Overconﬁdence 205
The Availability Heuristic 209
Short-Term Thinking 211
Loss Aversion 211
Conservatism and Representativeness 213
Conﬁrmation Bias 215
Hindsight Bias 218
Anchoring and Adjustment 219
The Narrative Fallacy 220
Prospect Theory 221
Summary 224
CHAPTER11 Generating Returns through Volatility 225
The Variance Premium 226
Reasons for the Variance Premium 232
Summary 234
CHAPTER12 The VIX 235
The VIX Index 236
VIX Futures 237
Volatility ETNs 239
Other VIX Trades 241
Summary 242
CHAPTER13 Leveraged ETFs 243
Leveraged ETFs as a Trade-Sizing Problem 246
A Long-Short Trading Strategy 246
Options on Leveraged ETFs 247
Summary 249
CHAPTER14 Life Cycle of a Trade 250
Pretrade Analysis 250
Posttrade Analysis 256
Summary 258
CHAPTER15 Conclusion 259
Summary 262
Resources 263
Directly Applicable Books 263
Thought-Provoking Books 266
Useful Websites 267
References 270
About the Website 282
About the Author 287
Index 288
```

## wiley-trading-volume-586

Titel: Trading with Intermarket Analysis: A Visual Approach to Beating the Financial Markets Using Exchange-Traded Funds
Seiten im PDF: 250

```text
Acknowledgments Introduction
PART I THE OLD NORMAL 17
CHAPTER 1 Intermarket Analysis: The Study of Relationships 19
CHAPTER 2 Review of the Old Normal 31
CHAPTER 3 The 1997–1998 Asian Currency Crisis 41
PART II THE 2000 AND 2007 TOPS 51
CHAPTER 4 Intermarket Events Surrounding the 2000 Top 53
CHAPTER 5 The 2002 Falling Dollar Boosts Commodities 63
CHAPTER 6 Asset Allocation Rotations Leading to the 2007 Top 75
CHAPTER 7 Visual Analysis of the 2007 Market Top 89
PART III THE BUSINESS CYCLE AND ETFS 105
CHAPTER 8 Intermarket Analysis and the Business Cycle 107
CHAPTER 9 The Impact of the Business Cycle on Market Sectors 121
CHAPTER 10 Exchange-Traded Funds 139
PART IV THE NEW NORMAL 145
CHAPTER 11 The Dollar and Commodities Trend in Opposite Directions 147
CHAPTER 12 Stocks and Commodities Become Highly Correlated 161
CHAPTER 13 Stocks and the Dollar 177
CHAPTER 14 The Link between Bonds and Stocks 195
CHAPTER 15 The Link between Bonds and Commodities 213
Conclusion: It’s All about Relationships 231
About the Author 243
Index 245
```

## wyckoff-2-0

Titel: Wyckoff 2.0: Structures, Volume Profile and Order Flow
Seiten im PDF: 342

```text
PREFACE
PART 1. ADVANCED CONCEPTS OF THE WYCKOFF 11
METHODOLOGY 11
1.1 The labels 13
1.2 Price vs. Volume 17
1.3 Types of advanced charts 20
1.3.1 Ticks charts 20
1.3.2 Volume charts 22
1.3.3 Range charts 22
1.4 Accumulation or failed Distribution 24
1.5 Structural failure 31
1.5.1 Weakness 32
1.5.2 Strength 33
1.6 Shortening of the Thrust (SOT) 35
1.7 Other types of structures 38
1.7.1 Sloping structures 39
1.7.2 Unusual schemes 56
PART 2. RESOLVING FREQUENTLY ASKED QUESTIONS
2.1 Efficient use of lines 62
2.1.1 The importance of the context 65
2.2 Label changes and scenario building 66
2.3 How to distinguish between accumulation and distribution? 72
2.4 How to analyze a chart from 0? 89
2.4.1 Structures 90
2.4.2 Trading zones 92
2.4.3 Lowering Temporality. Structures from highest to lowest.
2.4.4 Rising Temporality. Structures from lowest to highest.
2.5 What to do when the context is not clear? 101
2.5.1 The controller 102
PART 3. TODAY’S TRADING ECOSYSTEM 104
3.1 Types of financial market participants 106
3.2 Electronic markets 111
3.2.1 Algorithmic Trading 112
3.2.2 High Frequency Trading 113
3.3 Over The Counter (OTC) Markets 117
3.4 Dark Pools 120
3.5 Are markets random or deterministic? 124
3.5.1 The adaptive markets hypothesis 125
3.5.2 Where does the Wyckoff methodology fit in? 127
PART 4. THE IMPORTANCE OF VOLUME 129
4.1 Auction Market Theory 131
4.1.1 Variables 133
4.1.2 Perception of value 135
4.1.3 The four steps of market activity 138
4.2 The Law of Supply and Demand 142
4.2.1 Common errors of interpretation 142
4.2.2 BID/ASK, Spread and Liquidity 143
4.2.3 Types of participants based on their behavior 145
4.2.4 How does Price movement occur? 146
4.2.5 How do market turns occur? 149
4.3 Order types 152
4.3.1 Advanced features 154
4.4 Tools for Volume Analysis 157
4.4.1 Order book 157
4.4.2 Tape 161
4.4.3 Footprint 163
4.4.2 Delta 164
4.5 The Order Flow Problem 167
4.5.1 Problem #1 Price Divergence 173
4.5.2 Problem #2 Delta Divergence 175
4.5.3 Price and volume trader 177
4.5.4 Conclusion 178
PART 5. VOLUME PROFILE 180
5.1 Auction Market Theory + Volume Profile 182
5.2 Volume Profile Composition 184
5.3 Types of profiles 196
5.4 Difference between vertical and horizontal volume 202
5.5 Difference between Volume Profile and Market Profile 204
5.6 Profiles Shapes 208
5.6.1 P-shape profile 210
5.6.2 b-shape profile 212
5.7 Uses of Volume Profile 215
5.7.1 Identifying structures 215
5.7.2 Determining market bias 218
5.7.3 Analyzing trend health 224
5.7.4 VPOC Migration 228
5.7.5 Calibration of position management 235
5.8 Trading principles with value areas 236
5.8.1 Trading Range Principle 236
5.8.2 Reversion principle 238
5.8.3 Continuation Principle 241
5.8.4 Failed reversion principle 243
5.8.5 Summary table of the operating principle with value areas
PART 6. ORDER FLOW 247
6.1 Footprint reading 249
6.2 Imbalances 251
6.3 Turning pattern 253
6.3.1 Bearish turn patter: Buying Absorption and Initiative Selling 257
6.3.2 Bullish turn pattern: Selling Absorption and Initiative Buying 259
6.4 Continuation pattern 262
6.5 Fractality 268
PART 7. WYCKOFF 2.0 271
7.1 Context analysis 279
7.1.1 Trading Range Context 280
7.1.2 Trend Context 281
7.1.3 Trading Range 282
7.1.4 Trading in trend 285
7.2 Identification of trading zones and levels 290
7.3 Scenario Planning 296
7.4 Trading management 300
7.4.1 Entry 300
7.4.2 Stop Loss 305
7.4.3 Take Profit 308
7.4.4 What to do when the Price goes without us? 311
PART 8. CASE STUDIES 314
8.1 Euro/Dollar ($6E)currency cross 316
8.2 Pound/Dollar ($6B) currency cross 319
8.3 S&P500 ($ES) Index 322
8.4 American Dollar/Canadian Dollar currency cross ($6C) 325
8.5 Pound/Dollar ($6B) currency cross 328
8.6 Euro/Dollar currency cross ($6E) 332
BIBLIOGRAPHY
ACKNOWLEDGEMENTS
ABOUT THE AUTHOR 340
BOOKS BY THIS AUTHOR 341
```

## zero-to-hero-in-cryptocurrency-trading-pdf

Titel: Zero to Hero in Cryptocurrency Trading
Seiten im PDF: 339

```text
Preface
1 Introduction to Cryptocurrency Trading 18
Disclaimer
My journey into trading 19
Overview of the book’s structure 20
Market myths 21
I will find a successful strategy on YouTube 21
I will make money paying for trading signals 22
I will run a successful trading bot 24
I will successfully invest in copy-trading platforms 24
And why do these strategies, signals, and bots fail? 25
Summary
Exercises
Answers to the exercises
2 Understanding the Basics 32
A trader ’s psychology
Risk assessment questionnaire
Cryptocurrencies as an asset class 36
A candlestick story 37
Timeframes 39
Market participants 43
Types of markets 48
Summary
Exercises
3 Technical Analysis – Candles and Patterns 53
TradingView
Activities
Market patterns 63
I. The story of the pattern is more important than the pattern 63
II. The story changes as the pattern develops 64
III. Every pattern instance has a random outcome 65
IV. Seek confluence, not certainty
V. There’s always a pattern you haven’t noticed
Candlestick patterns
Hammer (bullish) versus Shooting Star (bearish) 66
Inverted Hammer (bullish) versus Hanging Man (bearish) 68
Doji (neutral) 70
Spinning Top (neutral) 71
Dragonfly Doji (bullish) versus Gravestone Doji (bearish) 72
Morning (Doji) Star (bullish) versus Evening (Doji) Star (bearish) 74
Bullish Engulfing versus Bearish Engulfing 75
Bullish Harami versus Bearish Harami 77
Three W hite Soldiers (bullish) versus Three Black Crows (bearish)
Marubozu (bullish or bearish) 80
Candlestick patterns questions 81
Activities
Chart patterns 82
Double Bottom (bullish) versus Double Top (bearish) 82
Inverse Head and Shoulders (bullish) versus Head and Shoulders (bearish) 84
Bull Flag (bullish) versus Bear Flag (bearish) 85
Cup and Handle (bullish) versus Inverted Cup and Handle (bearish) 87
Descending, ascending, symmetrical, and expanding triangles 88
Falling W edge (bullish) versus Rising W edge (bearish)
Ascending, Descending, and Horizontal (Parallel) Channels (or Rectangles) 91
Buildup, Breakout, and Breakdown 92
The Retest and the Fakeout (trend confirmation) 93
Differences between candlestick patterns and chart patterns 95
Chart pattern questions 95
Activities
Supply and demand 97
The law of demand 98
The law of supply 98
The market-clearing price 99
Activities
Support and resistance 100
Let’s speak in pictures 100
A game of randomness 103
Summary
4 Technical Analysis – Technical Indicators 105
Technical indicator categories
Trend indicators - moving averages 107
Repainting 109
Fees 110
Activities
Momentum indicators - relative strength index 111
RSI formula 113
Activities
Volatility - average true range 114
ATR formula 114
Activities
Volume - market volume 117
Activities
Trend analysis - divergences 123
Activities
Summary
5 The Centralized Exchange 132
W hat is the CEX?
Depositing money 133
Trading sections 133
Long versus short 134
Activities
Types of orders 135
Market orders 136
Limit orders
Stop limit orders 137
Stop market orders (only available in the futures markets) 138
OCO orders (spot and margin markets only) 139
Trailing stop orders 139
Other types of orders 140
Spot versus futures 141
Activities
Leverage and liquidation 142
Activities
The order book, market depth, commissions, spreads, and slippage 144
The market depth or depth of the market 146
Liquidity 149
The bid-ask spread 149
Slippage 150
Market makers
A metaphor for it all – 3Commas
Connecting to an exchange 152
SmartTrade 153
Paper trading/demo account 156
Your first (demo) trade 156
Activities
Summary
6 Money Management 162
Limiting losses 164
Limiting losses strategically
Limiting losses in the trading account
Limiting losses in trading 165
Activities
Position sizing 166
Method 1 – percent of equity (variation) 167
Method 2 – fixed fractional position sizing (also known as fixed risk position sizing) 169
Activities
Keeping a trading journal 171
Adjusting to the market 171
Handling emotions 172
Planning your trades
Your trading plan
Dollars or Bitcoin? 174
Summary
7 Finding Your Edge 176
Trading system essentials
Filters 178
The setup 178
The entry trigger 179
The stop loss
The take profit
Optional
The review 180
Identifying a trading pattern 180
YouTube/Twitter/Telegram/Discord/TradingView and other social channels 181
TradingView’s indicators and strategies 182
Learning PineScript or Python and get hired as a coder 182
Developing your own 183
Defining entry and exit points
Entries 184
Exits 185
The SHIELD mentality 185
Backtesting 186
Activities
Forward testing 189
Paper trading (the dry-run) 190
Live action 190
Testing checklist 192
Summary
8 Automated Trading 194
Technical requirements
Coding trading strategies – from Pine Script to Python and beyond
Coding an indicator in TradingView 195
Editing existing indicators 196
Making your own indicator 199
Converting an indicator into a strategy 200
Caveats when coding Pine Script strategies 204
Linking the strategy to a 3Commas bot 204
Coding a strategy in Freqtrade 205
Freqtrade intro 205
Directions for installation and configuration 206
Creating your own strategy 207
Trading ideas 213
Summary
Further reading 214
9 What’s Next? 216
10 BONUS – One Month of Trading 217
Preparing the tools 218
June 7, 2023 218
June 8, 2023 219
Trading
June 8 – BTC analysis
June, 10 – Trade 1 BTC/BUSD 227
Adding other coins to watch 231
June, 10 – Trade 2 ETH/BUSD 232
Using ATR bands 235
June, 10 – Trade 3 DATA/BUSD 236
June, 10 – Trade 4 GRT/BUSD 240
June, 12 – Trade 5 POLS/BUSD 244
June, 14 – Trade 6 XVS/BUSD 248
June, 14 – Trade 7 VIDT/BUSD 251
June, 14 and 16 – Trade 8 and 9 TOMO/BUSD 254
June, 16 – Trade 10 CELR/BUSD 260
June, 16 – Trade 11 ANT/BUSD 262
Using vFMSS 265
June, 16 – Trade 12 BAKE/BUSD (vFMSS) 266
June, 16 – Trade 13 VIDT/BUSD (vFMSS) 268
June, 17 – Trade 14 THETA/BUSD (vFMSS) 272
June, 17 – Trade 15 STG/BUSD (vFMSS) 275
June, 18 – Trade 16 GLMR/BUSD (the Crypto Pairs Screener) 279
Using SLs 282
June, 18 – Trade 17 ACH/BUSD (vFMSS) 282
June, 18 – Trade 18 KAVA/BUSD (vFMSS) 284
June, 18 – Trade 19 HOOK/BUSD (vFMSS) 287
June, 18 – Trade 20 GFT/BUSD (vFMSS) 290
June, 22 – Trade 21 KEY/BUSD (the Crypto Pairs Screener) 293
June, 23 – Trade 22 AGLD/BUSD 297
June, 22 – Trade 23 GLM/BUSD 299
June, 24 – Trade 24 OMG/BUSD (the Crypto Pairs Screener) 303
June, 25 – Taking a break 306
June, 26 – BTC analysis 306
June, 28 – PUNDIX/BUSD (a new trick for you) 308
June, 28 – XLM/BUSD 311
Final results 315
Index
Other Books You May Enjoy 334
```

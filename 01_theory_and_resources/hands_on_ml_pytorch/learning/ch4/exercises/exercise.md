1. Which linear regression training algorithm can you use if you have a training set with millions of features?

   > We can use Gradient Descent because it is able to compute all the features at the same time, so it scales well with more features

2. Suppose the features in your training set have very different scales. Which algorithms might suffer from this, and how? What can you do about it?

   > GD will suffer since i caluculates the MSE of each feature, if a certain feature has a bigger scale, it would take the algorithm a longer time to converge. To fix this we can use Standard Scaler to ensure all the features are in the same scale.

3. Can gradient descent get stuck ini a local minimum when training a logistic regression model?

   > Since a logistic regression mode is convex, it could not be stuck on a local minimum

4. Do all gradient descent algorithms lead to the same model, provided you let them run long enough?

   > Yes, but some may take a longer time, and need a smaller learning rate.

5. Suppose you use batch gradient descent and you plot the validation error at every epoch. if you notice that the validation error consistently goes up, what is likely going on? How can you fix this?

   > The model is overfitting, and it can be fixed by applying regularization or doing early stopping when the validation error increases after several epochs. Another posibility is that the learning large is too large, therefore the model is diverging.

6. Is it a good idea to stop mini-batch gradient descent immediately when the validation error goes up?

   > No, since mini batching takes a sample of the data, increasing validation error does not mean that the model is getting worse

7. Which gradient descent algorithm (among those we discussed) will reach the vicinity of the optimal solution the fastest? which will actually converge? How can you make the others converge as well?

   > SGD would be the fastest, but Batch GD will be the one that converges. SGD and Mini Batch GD will also converge, but will take a lot of time and smaller learning rate.

8. Suppose you are using polynonial regression. You plot the learning curves and you notice that there is a large gap between the training error and the validation error. What is happening? What are three ways to solve this?

   > This means that the model is overfitting, since it is good at training but bad at the validation. we can handle this by applying regularization which prevents the model to overfit the training data. We can also reduce the complexity of the model, or increase the size of the training set.

9. Suppose you are using ridge regression and you notice that the training error and the validation error are almost equal and fairly high. Would you say that the model suffers from high bias or high variance? Should you increase the regularization hyperparameters or reduce it?

   > Since the validation error is equal this meansn that the model suffers from a high bias. to reduce its bias, we need to increase the model complexity by reducing the regularization parameter.

10. Why would you want to use:
    1. Ridge regression instead of plain linear regression (i.e., without any regularization)
       > Without any regularization, a ridge regression is just a plain linear regression, so theres actually no reason to do this. But if regularization is applied, a regularized model will generally perform better.
    2. Lasso instead of ridge regression

       > Lasso regression will push the weights of the less important features to zero, therefore if we suspect that only several features are important, we can use lasso to do automatic feature selection.

    3. Elastic net instead of lasso regression

       > Lasso may overbehave and remove too much features, so it is usually better to use elastic net to regulate the lasso. So if we want elastic to behave like lasso without the erratic behaviour, we can set the l1_ratio in elastic close to 1

11. Suppose you want to classify pictures as outdoor/indoor and daytime/nightime. Should you implement two logistic regression classifiers or one softmax regression classifier

    > Two logistic regression classifiers, since this is a multi class classification not a multi label classification.

12. Implement batch gradient descent with early stopping for softmax regression without using Scikit-Learn, only Numpy. Use it on a classification task such as the iris dataset.

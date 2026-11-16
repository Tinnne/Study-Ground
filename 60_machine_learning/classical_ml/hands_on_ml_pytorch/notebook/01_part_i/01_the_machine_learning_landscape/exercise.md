# Chapter 1 Exercises

1. How would you define machine learning?
   Machine learning is bulding systems that is able to learn from data. Learning means it gets better at samoe tasks, given the performance measure

2. Can you name four types of application where it shines?

   - replace long list of written rules
   - build system that addapt to fluctuating environments
   - complex probles that does not have algorithmic solutions
   - help human learn

3. What is a labeled training set?
   It means that the data has a label column that shows the expected output of each instance

4. What are the two most common supervised task?

   - regression
   - classification

5. Can you name four common unsupervised tasks?

   - Clustering
   - Visualation
   - Dimensionality reduction
   - Association rule learning

6. What type of algorithm would you use to allow a robot to walk in various unknown terrains?

   - Reinforcement learning is the best, since it is the typical case that reinforcement learning tackles

7. What type of algorithm would you use to segment your customers into multiple groups?

   - clustering algorithm
   - labeling algorithm (if we have target labels)

8. Would you frame the problem of spam detection as a supervised learning problem or an unsupervised learning problem?
   supervised learning, since the model would need to have examples of a spam text

9. What is an online learning system?
   It means that the model learns incrementaly and is able to be continously fed new data

10. What is out of core learning?
    Out-of-Core learning is applid when the vast quantities of data cannot fit on a computer's main memory. An Out-of-Core algorthm splits the data into mini-batches and the model uses online learning to study from those data

11. What type of algorithm relies on a similarity measure to make predictions?
    An instance based learning use similarity measure to find the most similar instances

12. What is the difference between a model parameter and a model hyperparameter?
    A model parameter is the parameters of the model itself, on the other side hyperparameters are the values that affect the model's learning algorithm

13. What do model-base algorithms search for? what is the most common strategy they use to succeed? how do they make predictions?
    Model based algorithm search for an optimal value for the model parameter ensuring that the model will generalize well with new instances.

14. Can you name four of the main challenges in machine learning?

    - Lack of data
    - Poor datawuality
    - Non-representative data
    - Excessively complex model that overfit the data

15. If your model performs great on the training data but generalizes poorly to new instances, what is happening? can you name the three possible solutions?
    the model is overfitting if this happens, thes are the solutions:

    - Get more data
    - Simplify the model (simpler algo or reducing param&feature or model regularization)
    - Reduce noise on training data

16. What is a test set, and why would you want to use it?
    Test set are part of the data that is not being used for training. Test set simulates real data, which is used to simulate the model's performance on new instances

17. What is the purpose of a validation set?
    Validation set is used to compare models. makes it possible to pick the best hyperparameter, the test set is not used since using it will introduce data leakage

18. what is the train-dev set, when do you need it, and how do you use it?
    Train dev set is used to check if there's any mismatch between the training and testing data. The model will be trained using the train and be evaluated on train dev set and test set seperately. a difference in the models performance is an indication of data mismatch

19. what can go wrong if you tune the hyperparameters using the test set?
    If we do that, then the model will overfit with the test set makes the general performance worse

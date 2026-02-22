#matrics creation
#import numpy as np
#matrix=np.array([[1,2,3],[4,5,6]])
#print(matrix)

#performing matrix multiplication in ml
import numpy as np
matrix_A=np.array([[1,2,3],[4,5,6]])
matrix_B=np.array([[7,8,6],[3,9,0]])
matrix_C=np.trace(matrix_A)
print(matrix_C)
#probability in machine learning
#----> it plays a crucial roles  in various aspects of ml,helping us model uncertainty,make decisions and build Predictive models
# 1 probabilistic models
     #1.1.Naive Bayes Classifier:based on bayes theoram -->used for text classification and spam detection
     #1.2.Hidden Markov Models(HMMs):used for sequential dat modeling,such as speech recognition and part-of-speech tagging
     #1.3.Gaussian Mixture Models(GMMs):used for density estimation,often in applications like image segmentation
# 2 Bayesian inference
# 3.decision trees

# bayes theoram
# P(A|B)=[P(B|A).P(A)]/P(B)
#WHERE
# P(A|B) is the conditional prob of vent A given event B
# P(B|A) is the conditional prob of event B given event A
# P(A) is the prior prob of event A
# P(B) is the prior prob of evnt B
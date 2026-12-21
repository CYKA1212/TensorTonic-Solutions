import math
import numpy as np
def maxfinder(x:list) -> int:
    for i in range(len(x)):
        if x[i]==max(x):
            return i
def gaussian_naive_bayes(X_train: list, y_train: list, X_test: list) -> list:
    """
    Returns a predicted class label for every test sample.
    """
    # Write code here
    a=max(y_train)+1
    prior=[0]*a
    for i in range(len(y_train)):
        prior[y_train[i]]+=1/len(y_train)
    mu=[]
    for j in range(a):
        appender=[0]*len(X_train[0])
        ctr=0
        for i in range(len(X_train)):
            if y_train[i]==j:
                ctr+=1
                for k in range(len(X_train[0])):
                    appender[k]+=X_train[i][k]
        mu.append([x/ctr for x in appender])
    var=[]
    for j in range(a):
        appender=[0]*len(X_train[0])
        ctr=0
        for i in range(len(X_train)):
            if y_train[i]==j:
                ctr+=1
                for k in range(len(X_train[0])):
                    appender[k]+=(X_train[i][k]-mu[j][k])**2
        var.append([x/ctr+1e-9 for x in appender])
    ans=[]  
    for i in range(len(X_test)):
        posterior=[]
        for j in range(a):
            sum=np.log(prior[j])
            for k in range(len(X_test[0])):
                sum+=-1*np.log(2*math.pi*var[j][k])/2-(X_test[i][k]-mu[j][k])**2/(2*var[j][k])
            posterior.append(sum)
        ans.append(maxfinder(posterior))    
    return ans       
        
    
    
    pass
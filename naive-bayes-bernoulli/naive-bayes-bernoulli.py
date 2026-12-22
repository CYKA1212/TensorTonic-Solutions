import numpy as np

def naive_bayes_bernoulli(X_train: list, y_train: list, X_test: list) -> np.ndarray:
    """
    Returns a NumPy array of log posteriors.
    """
    # Write code here
    theta=[]
    a=max(y_train)+1
    N=[0]*(max(y_train)+1)
    for i in range(max(y_train)+1):
        for j in range(len(y_train)):
            if y_train[j]==i:
                N[i]+=1
   
    for i in range(a):
        appender=[]
        
        for j in range(len(X_train[0])):
            Njc=0
            
            for k in range(len(X_train)):
                if y_train[k]==i:
                    if X_train[k][j]==1:
                        Njc+=1
            thetajc=(Njc+1)/(N[i]+2)
            appender.append(thetajc)
        theta.append(appender)
    ans=[]
    for i in range(len(X_test)):
        
        
        appender=[]
        for j in range(a):
                
            sum=np.log(N[j]/len(y_train))
            for k in range(len(X_test[0])):
                sum+=X_test[i][k]*np.log(theta[j][k]) + (1-X_test[i][k])*np.log(1-theta[j][k])
            appender.append(sum) 
        ans.append(appender)
    return ans
    pass
def lag_features(series: list, lags: list) -> list:
    """
    Returns the lag feature matrix.
    """
    # Write code here
    time=max(lags)
    answer=[]
    while time<len(series):
        appender=[]
        for i in range(len(lags)):
            
            appender.append(series[time-lags[i]])
        answer.append(appender)
        time+=1
    return answer  
    pass
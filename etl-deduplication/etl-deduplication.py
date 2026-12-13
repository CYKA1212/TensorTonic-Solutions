def deduplicate(records: list, key_columns: list, strategy: str) -> list:
    """
    Returns a list of selected records.
    """
    # Write code here
    ans=[]
    keys=[]
    dict={}
    for i in range(len(records)):
        tup=tuple(records[i][column] for column in key_columns)
        if tup not in keys:
            keys.append(tup)
        dict.setdefault(tup, []).append(records[i])
    for i in range(len(keys)):
        bucket=dict[keys[i]]
        if strategy=="first":
            ans.append(bucket[0])
        elif strategy=="last":
            ans.append(bucket[-1])
        else:
            ans.append(min(bucket, key=lambda r: sum(1 for v in r.values() if v is None)))
    return ans   
    pass
def get_states(returns):
    states=[]
    for r in returns:
        if r>0.01:
            states.append("Bull")
        elif r<-0.01:
            states.append("Bear")
        else:
            states.append("Sideways")
    return states
def transition_matrix(states):
    unique=["Bull","Bear","Sideways"]
    matrix={s:{t:0 for t in unique}for s in unique}
    for i in range(len(states)-1):
        matrix[states[i]][states[i+1]]+=1
    for s in unique:
        total=sum(matrix[s].values())
        for t in unique:
            matrix[s][t]=matrix[s][t]/total if total else 0
    return matrix
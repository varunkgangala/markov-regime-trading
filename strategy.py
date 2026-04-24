def predict_next_state(current,matrix):
    if current not in matrix:
        return "Sideways"
    return max(matrix[current],key=matrix[current].get)
def generate_signal(state):
    if state=="Bull":
        return "BUY"
    elif state=="Bear":
        return "SELL"
    return "HOLD"
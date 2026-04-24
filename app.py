import streamlit as st
import matplotlib.pyplot as plt
from data import get_data
from markov_model import get_states,transition_matrix
from strategy import predict_next_state,generate_signal
st.set_page_config(page_title="Markov Quant Model",layout="wide")
st.title("Markov Chain Market Regime Model")
st.write("App started")
symbols=st.sidebar.multiselect("Select Stocks",["RELIANCE.NS","TCS.NS","INFY.NS","HDFCBANK.NS","ICICIBANK.NS"],default=["RELIANCE.NS"])
period=st.sidebar.selectbox("Period",["6mo","1y","2y"],index=1)
df=get_data("RELIANCE.NS","1y")
st.write(df.head())
st.write(df.shape)
results=[]
for symbol in symbols:
    st.write("Processing:",symbol)
    df=get_data(symbol,period)
    st.write("Shape:",df.shape)
    if df is None or df.empty:
        st.warning(f"No data for {symbol}")
        continue
    if len(df)<10:
        st.warning(f"Not enough data for {symbol}")
        continue
    states=get_states(df["returns"])
    matrix=transition_matrix(states)
    if len(states)==0 or states[-1] not in matrix:
        continue
    current_state=states[-1]
    next_state=predict_next_state(current_state,matrix)
    signal=generate_signal(next_state)
    confidence=max(matrix[current_state].values()) if len(matrix[current_state])>0 else 0
    results.append((symbol,current_state,next_state,signal,confidence,df))
st.subheader("Summary")
if len(results)==0:
    st.warning("No valid data available")
for symbol,current_state,next_state,signal,confidence,df in results:
    st.write(f"{symbol}")
    col1,col2,col3,col4=st.columns(4)
    col1.metric("Current",current_state)
    col2.metric("Next",next_state)
    col3.metric("Signal",signal)
    col4.metric("Confidence",round(confidence,3))
    st.line_chart(df["Close"])
    fig,ax=plt.subplots()
    ax.plot(df["returns"])
    ax.set_title(f"{symbol} Returns")
    st.pyplot(fig)
st.subheader("Comparison Table")
summary=[{"Stock":s,"Current":c,"Next":n,"Signal":sig,"Confidence":conf}for s,c,n,sig,conf,_ in results]
st.dataframe(summary)
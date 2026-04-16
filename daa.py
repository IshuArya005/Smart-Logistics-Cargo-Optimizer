import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Knapsack Optimizer", layout="wide")

st.markdown("<h1 style='text-align:center;'>📦 Smart Cargo Optimizer</h1>", unsafe_allow_html=True)
st.markdown("### Maximize Profit using Fractional Knapsack Algorithm")

# Sidebar
st.sidebar.header("⚙️ Controls")
n = st.sidebar.slider("Number of Items", 1, 10, 4)
capacity = st.sidebar.number_input("Knapsack Capacity", 1, 100, 20)

items = []

st.sidebar.markdown("### Enter Item Details")

for i in range(n):
    value = st.sidebar.number_input(f"Value {i}", 1, 100, key=f"v{i}")
    weight = st.sidebar.number_input(f"Weight {i}", 1, 50, key=f"w{i}")
    items.append((value, weight))

# Fractional Knapsack Function
def fractional_knapsack(capacity, items):
    items = sorted(items, key=lambda x: x[0]/x[1], reverse=True)

    total_value = 0
    selected = []

    for value, weight in items:
        if capacity >= weight:
            capacity -= weight
            total_value += value
            selected.append((value, weight, 1))
        else:
            fraction = capacity / weight
            total_value += value * fraction
            selected.append((value, weight, round(fraction, 2)))
            break

    return total_value, selected

# Run Button
if st.button("🚀 Optimize Cargo"):
    total_value, selected = fractional_knapsack(capacity, items)

    col1, col2 = st.columns(2)

    # LEFT: Table
    with col1:
        st.subheader("📊 Selected Items")

        df = pd.DataFrame(selected, columns=["Value", "Weight", "Fraction Taken"])
        st.table(df)

        st.success(f"💰 Maximum Value: {round(total_value, 2)}")

    # RIGHT: Graph
    with col2:
        st.subheader("📈 Value Distribution")

        values = [v for v, w, f in selected]

        plt.figure()
        plt.bar(range(len(values)), values)
        plt.xlabel("Items")
        plt.ylabel("Value")
        plt.title("Selected Item Values")

        st.pyplot(plt)
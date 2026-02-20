import math
import streamlit as st

def poisson_over_0_5(xg):
    return 1 - math.exp(-xg)

def poisson_over_1_5(xg):
    return 1 - (math.exp(-xg) * (1 + xg))

def hybrid_1h_model(home_scored, home_conceded,
                    away_scored, away_conceded,
                    tempo_factor=1.0):

    home_xg = (home_scored + away_conceded) / 2
    away_xg = (away_scored + home_conceded) / 2

    total_xg = (home_xg + away_xg) * tempo_factor

    return poisson_over_0_5(total_xg), poisson_over_1_5(total_xg)

st.title("1H Goal Model")

st.subheader("Enter 1H Stats")

home_scored = st.number_input("Home scored 1H avg", 0.0, 5.0, 1.0)
home_conceded = st.number_input("Home conceded 1H avg", 0.0, 5.0, 0.5)
away_scored = st.number_input("Away scored 1H avg", 0.0, 5.0, 0.8)
away_conceded = st.number_input("Away conceded 1H avg", 0.0, 5.0, 0.7)

st.subheader("Match Tempo")

tempo_factor = st.slider("Tempo factor", 0.5, 1.5, 1.0)

if st.button("Calculate"):
    over05, over15 = hybrid_1h_model(
        home_scored, home_conceded,
        away_scored, away_conceded,
        tempo_factor
    )

    st.write("Over 0.5 1H probability:", round(over05, 3))
    st.write("Over 1.5 1H probability:", round(over15, 3))

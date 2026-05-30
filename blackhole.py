import scipy 
import numpy as np 
import pandas as pd 
import matplotlib.pyplot as plt 

import seaborn as sns 
import sympy as sp 


# Define the correction equation for the black hole 

x, y, a, b, k = sp.symbols('x y a b k', real=True)

r = sp.sqrt((x - a)**2 + (y - b)**2)

phase = k / r


expr = (
    sp.cos(sp.pi * ((x - a) * sp.cos(phase))) - (y - b) * sp.sin(phase + a)
    + sp.pi * ((x - a) * sp.sin(phase) + (y - b) * sp.cos(phase + b))
)

print(expr)

# Streamlit plus Class definition 

import streamlit as st

class blackhole: 

    def __init__(self, expr): 
        self.expr = expr 
        
    def plot(self, vals): 
        expr_sub = self.expr.subs(vals)
        
        f = sp.lambdify((x, y), expr_sub, 'numpy')

        X, Y = np.meshgrid(np.linspace(-5, 5, 300), np.linspace(-5, 5, 300))
        Z = f(X, Y)
        Z = np.where(np.abs(Z) > 1e6, np.nan, Z)

        fig, ax = plt.subplots(figsize=(7, 6))        
        c = ax.contourf(X, Y, Z, levels=50, cmap="inferno")
        fig.colorbar(c, ax=ax)
        ax.set_title('Black Hole Simulation')
        ax.set_xlabel('x')
        ax.set_ylabel('y')
        return fig    

st.title("Black Hole Simulation")

k_vals = st.select_slider("Choose the strength level:", list(range(0,11)), value=7)
a_vals = st.select_slider("Choose coordinate a:", list(range(-10,11)), value=0)
b_vals = st.select_slider("Choose coordinate b:", list(range(-10,11)), value=0) 
vals = {a: a_vals, b: b_vals, k: k_vals}


BH = blackhole(expr) 

BHplot = BH.plot(vals)

st.pyplot(BHplot)
import streamlit as st
import seaborn as sns 
import matplotlib.pyplot as plt

sns.set_theme(style="whitegrid")

tips=sns.load_dataset("tips")

st.title("seaborn bootcamp tips data visualization app")
st.write("this is the simple appti visualize the tips dataset using seaborn.")


def display_plot(title,plot_func,):
    st.subheader(title)
    fig, ax=plt.subplots(figsize=(8,6))
    plot_func(ax=ax)
    st.pyplot(fig)
    plt.close()
    


def scatter_plot(ax):
    sns.scatterplot(data=tips,x="total_bill",y="tip",hue="time",size="size",palette="deep",ax=ax)
    ax.set_title("scatterplot of total Bill vs Tip")\
        
def line_plot(ax):
    sns.lineplot(data=tips,x="size",y="total_bill",hue="sex",ci=None,marker="o",ax=ax)
    ax.set_title("LinePlot of total bill vs size")
    
def bar_plot(ax):
    sns.barplot(data=tips, x='day',y='total_bill',hue='sex',palette='muted',ax=ax)
    ax.set_title("Barplot of total Bill by day")
    
def box_plot(ax):
    sns.boxplot(data=tips,x='day',y='tip',hue='smoker',palette='Set2',ax=ax)
    ax.set_title("Boxplot of Tips by Day and smoker stastus")
    
def violin_plot(ax):
    sns.violinplot(data=tips,x="day",y="total_bill", hue="time",split=True,palette="pastel",ax=ax)
    ax.set_title("violin plot of total bill by day and time")
    
def count_plot(ax):
    sns.countplot(data=tips,x="day",hue="smoker",palette="dark",ax=ax)
    ax.set_title("count of day by smoker starters")
    
def reg_plot(ax):
    sns.regplot(data=tips,x="total_bill",y="tip",scatter_kws={'s':50},line_kws={'color':'red'},ax=ax)
    ax.set_title("Regression plot of total bill vs tips")
    
def hist_plot(ax):
    sns.histplot(data=tips,x="total_bill",bins=20,kde=True,color="blue",ax=ax)
    ax.set_title("Histogram of total bill with kde")
    
def pair_plot(ax):                                                               
    sns.pairplot(tips,hue="sex",vars=["total_bill","tip","size"],palette="husl")
    ax.set_title("pair plot:numerical variables by gender",y=1.02)

    
def cat_plot(ax):
    sns.catplot(data=tips,x="day",y="tip",hue="sex", kind="point",palette="bright",ax=ax)
    ax.set_title("catplot(point)=Tips by day and gender")
    
def joint_plot(ax):
    sns.jointplot(data=tips, x="total_bill",y="tip",kind="scatter",hue="smoker",color="purple",palette="coolwarm",ax=ax)
    ax.set_title("jointplot:total bill vs tip",y=1.02)
    
def strip_plot(ax):
    sns.stripplot(data=tips,x="day",y="tip",hue="sex",jitter=True,palette="Set1",ax=ax)
    ax.set_title("Strip plot:Tips by data and gender")
    
    
def kde_plot(ax):
    sns.kdeplot(data=tips,x="total_bill",hue="sex",fill= True,palette="tab10",ax=ax)
    ax.set_title("kde plot:Total bill density by gender")
    
    
display_plot("Scatter Plot",scatter_plot)
display_plot("Line Plot",line_plot)
display_plot("Bar Plot",bar_plot)
display_plot("Box Plot",box_plot)
display_plot("Violin Plot",violin_plot)
display_plot("Count Plot",count_plot)
display_plot("Regression Plot",reg_plot)
display_plot("Histogram Plot",hist_plot)
display_plot("Pair Plot",pair_plot)
display_plot("Cat Plot",cat_plot)
display_plot("Joint Plot",joint_plot)
display_plot("Strip Plot",strip_plot)
display_plot("Kde Plot",kde_plot)
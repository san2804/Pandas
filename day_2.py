import pandas as pd

fruits = pd.DataFrame({'Apples': [30], 'Bananas': [21]})
#print(fruits)

fruit_sales = pd.DataFrame({'Apples': [35, 41], 'Bananas': [21, 34]}, index=['2017 Sales', '2018 Sales'])
#print(fruit_sales)

ingredients = pd.Series(
    ["4 cups", "1 cup", "2 large", "1 can"],
    index=["Flour", "Milk", "Eggs", "Spam"],
    name="Dinner",
)
#print(ingredients)

reviews = pd.read_csv("../input/wine-reviews/winemag-data_first150k.csv", index_col=0)
print(reviews.head())
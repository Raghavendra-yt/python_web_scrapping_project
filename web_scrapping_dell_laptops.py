import requests
import pandas
from bs4 import BeautifulSoup

response = requests.get("https://www.dell.com/en-in/shop/scc/scr/laptops")
# print(response)

soup = BeautifulSoup(response.content, 'html.parser')
# print(soup)

names = soup.find_all('h3',class_="ps-title")
name_laptops = []
for i in names[0:12]:
    d=i.get_text()
    name_laptops.append(d)
# print(name_laptops)
list_laptops_A = [v.strip("\n") for v in name_laptops]
print(list_laptops_A)

models = soup.find_all('div',class_="ps-model-number")
model = []
for i in models:
    d=i.get_text()
    model.append(d)
# print(model)
new_list_1 = [ v[7:11] if len(v)<15 else v[7:14] for v in model]
# print(new_list_1)

displays = soup.find_all('div',class_="ps-display-spec")
display = []
for i in displays:
    d=i.get_text()
    display.append(d) 
# print(display)
new_list_2 = [ v[9:13] if len(v)<26 else v[9:25] for v in display] 
# print(new_list_2)

ratings = soup.find_all('span',class_="ratings-text")
rating = []
for i in ratings[0:24]:
    d=i.get_text()
    rating.append((d)) 
# print(rating)
new_list_1
ratings1=[rating[v] for v in range(len(rating)) if v%2==0]
reviews=[rating[v] for v in range(len(rating)) if v%2==1]

features = soup.find_all('ul',class_="key-feature-highlights-ul key-feature")
feature = []
for i in features:
    d=i.get_text()
    feature.append(d) 
# print(feature)
cleaned_specs = []
for block in feature:
    lines = block.split("\n")
    specs = [line.strip() for line in lines if line.strip()]
    specs_five = specs[:5]
    cleaned_specs.extend(specs_five)
# print(cleaned_specs)
spes1=[cleaned_specs[v] for v in range(len(cleaned_specs)) if v%5==0]
spes2=[cleaned_specs[v] for v in range(len(cleaned_specs)) if v%5==1]
spes3=[cleaned_specs[v] for v in range(len(cleaned_specs)) if v%5==2]
spes4=[cleaned_specs[v] for v in range(len(cleaned_specs)) if v%5==3]
spes5=[cleaned_specs[v] for v in range(len(cleaned_specs)) if v%5==4]

prices = soup.find_all('span',class_="ps-variant-price-amount")
price = []
for i in prices:
    d=i.get_text()
    price.append(d) 
# print(price)

data = {
    "Name":list_laptops_A,
    "Model":new_list_1,
    "Display":new_list_2,
    "Ratings":ratings1,
    "Reviews":reviews,
    "Specs 1":spes1,
    "Specs 2":spes2,
    "Specs 3":spes3,
    "Specs 4":spes4,
    "Price":price
}
# print(data)
# print(len(name),len(new_list_1),len(new_list_2),len(ratings1),len(reviews),len(spes1),len(spes2),len(spes3),len(spes4),len(price))
df = pandas.DataFrame(data)
# # print(df)
df.to_csv("DELL laptops data.csv") 

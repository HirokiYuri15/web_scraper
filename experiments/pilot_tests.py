from constants import HTML

from bs4 import BeautifulSoup
import requests

soup = BeautifulSoup(HTML, "lxml")

div_tag = soup.find("div")
div_name = div_tag.name

print(f"div_name: {div_name}")

product_div = soup.select_one("div.product")
print(f"first product: {product_div.attrs}")

first_product_link = product_div.find("a")
print(f"\nproduct link: {first_product_link.get("href")}")
print(f"target: {first_product_link.get("target")}")

out_of_stock = soup.select_one("div.clearance")
out_of_stock_a_tag = out_of_stock.find("a")
out_of_stock_a_link = out_of_stock_a_tag.get("href")

if out_of_stock_a_link is None:
    print("no link available")
else:
    print(out_of_stock_a_link)
    
product_class = product_div.get("class")

if "featured" in product_class or "new" in product_class:
    for state in product_class[1:]:
        print(f"this product is {state}")


first_product_price = product_div.get("data-price")
first_product_name_tag = product_div.find("h2")
first_product_name = first_product_name_tag.get_text()
print(f"{first_product_name} costs {first_product_price}$")



print("---------------- all product attrs ---------------------")

all_products = soup.select("div.product")

for product in all_products:
    print(f"\n{product.attrs}")
    product_attrs = product.attrs
    product_id = product_attrs.get("id")
    product_classes = product_attrs.get("class")
    product_tag = product.find(["h1", "h2", "h3", "h4", "h5", "h6"])
    print(f"product id: {product_id}")
    print(f"product classes: {product_classes}")
    print(f"product tag: {product_tag.name}")

print("\n----------------------------------------")

for product in all_products:
    product_image = product.find("img")
    if product_image is None:
        print("\nno image")
    else:   
        product_image_attrs = product_image.attrs
    
        product_image_src = product_image_attrs.get("src")
        product_image_alt = product_image_attrs.get("alt")
        product_image_classes = product_attrs.get("class")
        
        print(f"\nsource: {product_image_src}")
        print(f"Alt text: {product_image_alt}")
        
        if product_image_classes is None:
            print("Has classes: False")
        else:
            print("Has classes: True")

print("\n----------------------------------------")
     
urls = list(map(lambda product: product.find("a").get("href"), all_products))

for index, url in enumerate(urls):
    print(f"Link{index}: {url if url else "No link"}") 
        
    
        
    

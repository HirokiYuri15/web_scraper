try:
    from constants import HTML1
    from bs4 import BeautifulSoup
    import json
    import requests
    
except ImportError as I:
    print(f"Import Error: {I} at product_info_extractor.py")
    
except Exception as E:
    print(f"An error occurred: {E} at product_info_extractor.py")

def product_info_extractor(products_div: BeautifulSoup) -> dict:
    """Extracts product information from a given BeautifulSoup div element."""
    products = []
    for product_div in products_div:
        product_attrs = product_div.attrs
        if product_attrs is None:
            return products
        
        try:
            product_id = product_attrs.get("id", "N/A")  if product_attrs.get("id") else "N/A"
            product_classes = product_attrs.get("class", "N/A") if product_attrs.get("class") else "N/A"
            product_title = product_div.find(["h1", "h2", "h3", "h4", "h5", "h6"]).get_text()
            product_price = product_attrs.get("data-price", "N/A") if product_attrs.get("data-price") else "N/A"
            product_link = product_div.find("a").get("href", "N/A") if product_div.find("a") else "N/A"
            
        except Exception as E:
            print(f"An error occurred while extracting product info: {type(E).__name__}: {E}")
            continue
    
        product_dictionary = {"Product_id": product_id,
                            "Product_classes": product_classes,
                            "Product_title": product_title,
                            "Product_price": product_price,
                            "Product_link": product_link}
        
        products.append(product_dictionary)
    return products

def print_clean_output(products: dict):
    product_num = len(products)
    if product_num == 0:
        print("no products are available")
        return 
    print(f"Number of products: {product_num}")
    
    for index, product in enumerate(products):
        print(f"\n ⚠️---------- Product {index} -------------⚠️")
        for key, value in product.items():
            print(f"{key} : {value}")
        
def convert_to_json(products: dict):
    try:
        existing_products = []
        try:
            with open("json_format.json", mode="r", encoding="utf-8") as file:
                existing_products = json.load(file)
        except FileNotFoundError:
            existing_products = []
        
        # Merge existing and new products
        all_products = existing_products + products
        
        # Write updated list
        with open("json_format.json", mode="w", encoding="utf-8") as file:
            json.dump(all_products, file, indent=4)
    except Exception as E:
        print(f"Error: {E}")
    
soup = BeautifulSoup(HTML1, "lxml")
first_div = soup.find("div")

first_div = first_div.select("div.product")
all_products = product_info_extractor(first_div)

print_clean_output(all_products)
convert_to_json(all_products)

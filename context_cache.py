import json
from pathlib import Path


class ContextCache:
    def __init__(self):
        self.catalog_context = ""

    def load_catalog(self):
        """
        Load products.json and create a single text context.
        This happens only once when the application starts.
        """

        file_path = Path("app/data/products.json")

        with open(file_path, "r", encoding="utf-8") as file:
            products = json.load(file)

        context = []

        for product in products:
            context.append(
                f"""
Product ID: {product['id']}
Name: {product['name']}
Brand: {product['brand']}
Category: {product['category']}
Color: {product['color']}
Available Sizes: {", ".join(product['size'])}
Price: ${product['price']}
Description: {product['description']}
"""
            )

        self.catalog_context = "\n".join(context)

        print("✅ Catalog loaded into Context Cache")

    def get_context(self):
        return self.catalog_context


# Singleton Cache Object
context_cache = ContextCache()
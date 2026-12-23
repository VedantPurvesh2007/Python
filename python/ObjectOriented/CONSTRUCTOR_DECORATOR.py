# THE EXPLAINATION OF THIS SCRIPT IS ON CONSTRUCTOR_DECORATOR.py FILE SO,DO CHECKIT OUT..
gst_rates = {
    'Nike': {'sgst': 0.1, 'cgst': 0.1},
    'Puma': {'sgst': 0.11, 'cgst': 0.11}
}

def apply_brand_gst(cls):
    original_init = cls.__init__  # Step 1: Save original constructor
    
    def new_init(self, brand, base_price):
        # Step 2: Calculate GST
        if brand=='Nike':
            sgst = (base_price * gst_rates.get('Nike','Not found').get('sgst')) / 100  
            cgst = (base_price * gst_rates.get('Nike','Not found').get('sgst')) / 100  
            total_price = base_price + sgst + cgst
        elif brand=='Puma':
            sgst = (base_price * gst_rates.get('Puma','Not found').get('sgst')) / 100  
            cgst = (base_price * gst_rates.get('Puma','Not found').get('sgst')) / 100  
            total_price = base_price + sgst + cgst
            
        
        # Step 3: Call the original constructor with modified price
        original_init(self, brand, total_price)
    
    cls.__init__ = new_init  # Step 4: Replace original __init__
    return cls # cls HAS RETURN BECAUSE DURING FIRST EXECUTION OF @apply_brand_gst BEFORE OBJECT CREATE IT HELP US TO TO REPLACE new_init() METHOD 
    # WITH CLASS CONSTRUCTOR SO, WHEN INSTANCE(OBJECT) IS CREATED THAN IT DIRECTLY GOES TO new_init() FUNCTION..

def main(): # just class enclosed in function now the above function is come below the main function still it safely call and if you wanting to know how, then open file function_calling_concept_with3_scenario.py
    
    @apply_brand_gst
    # Clothing_Shop=apply_brand_gst(Clothing_Shop)
    class Clothing_Shop:
        def __init__(self, Brand_name, price):
            self.Brand_name = Brand_name
            self.__price = price  # Price now includes GST
    
        def show(self):
            return self.__price 

    # For Nike: GST = 0.1% + 0.1% = 0.2% on ₹7000 → ₹14 GST
    Y = Clothing_Shop('Nike', 7000)  
    print(f'Brand: {Y.Brand_name}, Price with GST: ₹{Y.show()}')  
    # Output: Brand: Nike, Price with GST: ₹7014.0

    # For Puma: GST = 0.11% + 0.11% = 0.22% on ₹7000 → ₹15.4 GST
    Z = Clothing_Shop('Puma', 7000)
    print(f'Brand: {Z.Brand_name}, Price with GST: ₹{Z.show()}')  
    # Output: Brand: Puma, Price with GST: ₹7015.4

main()
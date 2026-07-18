class Phone:  # Definicion de la clase
   def __init__(self, brand, model, camara): # constructor 
    self.brand = brand # atributos
    self.model = model
    self.camara = camara


new_phone = Phone('Kiosera HYdra','Y-121','48mp') # Instancia de una clase o Objeto.

print(f'This is the brand: {new_phone.brand}') # accediendo a los atributos 
print(f'This is the model: {new_phone.model}')
print(f'This is a camara: {new_phone.camara}')
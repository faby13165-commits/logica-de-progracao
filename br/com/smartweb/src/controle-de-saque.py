print("==================SMARTWEB==============")   

valor = float(input("Digite o valor do saque: "));

if valor <= 0:
    ("Valor inválido!")
else:
    nota200 = valor // 200;
    resto =  valor % 200;
    
    nota100 = valor // 100;
    resto = valor % 100;
    
    nota50 = valor // 50;
    resto = valor % 50;
    
    
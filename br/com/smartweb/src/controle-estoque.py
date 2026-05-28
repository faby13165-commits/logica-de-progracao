venda = float(input("digite o valor de venda ou -1:")) 
i=0
total=0


 
    

while venda != -1:
    i+=1 
    total+= venda
    venda = float (input("digite o valor de venda ou -1 para sair:"))
 
    if i > 0:
        media = total / i
    else:
        media = 0
    
    print("==== RELATÓRIO DO SISTEMA DE VENDAS ====")
    print(f"\nQuantidade de vendas:{i}")
    print(f"\nTotal vendido: R${total:.2f}")
    print(f"\nMédia das vendas: R${média:.2f}")   
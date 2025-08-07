def valid_numbers(prompt):
    while True:
        try:    
            number = int(input(prompt))
            if 1 <= number <=3999:
                return number
            else:
                print("Erro: Insira um número entre 1 e 3999: ")
        except ValueError:
            print("Erro: Insira um valor numerico inteiro")
        
def valid_op(op):  
    while True:
        option = input(op).lower().strip()
        if option in "n":
            return False
        elif option in "s":
            return True
        else:
            print("Opção invalida. Digite 'S' ou 'N': ")
from package.converter import romanizer
import package.validate as vd

def main():
    print("="*80)
    print("Calculadora de números romanos")
    print("="*80)

    i=0
    op = True
        
    while op:
        i+=1
        prompt = f"Insira o {i}º número que deseja converter(até 3999): "
        number = vd.valid_numbers(prompt)
        
        print("*"*80)
        print(f"O equivalente de {number} em algarismo romano é {romanizer(number)}")
        print("*"*80)
        
        p = "Deseja inserir mais números? S/N "
        op = vd.valid_op(p)
    print("Programa finalizado. Até a próxima!")
        
if __name__ == "__main__":
    main()
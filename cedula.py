def val_cedula(cedula):

    if len(cedula) != 10 and not cedula.isdigit():
        return False


    provincia = int(cedula[:2])
    tercer_digito = int(cedula[2])  #0 . 1 . 2

    if provincia  < 1 and provincia > 24  and tercer_digito > 5:
        return False
    
    coeficientes = [2, 1, 2, 1, 2, 1, 2, 1, 2]
    vericador = int(cedula[9])
    suma = 0

    for i in range(9):

        valor = int(cedula[i]) * coeficientes[i]
        suma += (valor - 9) if valor >= 10 else valor

        
        
    residuo = suma % 10
    resultado = 0 if residuo == 0 else 10 - residuo
    return resultado == vericador


print(val_cedula("0705682628")) 

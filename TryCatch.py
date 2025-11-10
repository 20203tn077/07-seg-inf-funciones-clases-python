print('\n\nPRUEBA DE ERROR POR ÍNDICE INEXISTENTE\n')

lista = [1, 2.5, 'cadena', [5,6] ,4]

error=0
try:
    lista.index('cardenas')
except:
    print("Something went wrong")
    error=1
finally:
    if error != 0:
        print("There was errors")
    else:
        print("Everything is ok")
        
        
print('\n\nPRUEBA DE ERROR POR ARCHIVO INEXISTENTE\n')

try:
    f = open("newfile.txt")
    try:
        f.write("New line")
    except:
        print("Went wrong when writing")
    finally:
        f.close()
        print("File closed")
except:
    print("Went wrong when opening")
def infixpostfix(tokens:list[str])->list[str]:
    force={'+':1,'-':1,'*':2,'/':2}#hiérarchie des operations
    output=[]
    opstack=[]
    for token in tokens:
        if token.replace(".",",1").isdigit():#nombre
            output.append(token)
        elif token in force:#si cest un opéateur
                
            while opstack and opstack[-1] !="(" and force[token]<=force[opstack[-1]]:
                output.append(opstack.pop())
            opstack.append(token)
        elif token=="(":#gauche
                opstack.append(token)
        elif token==")":#droite
                while opstack and opstack[-1]!="(":
                    output.append(opstack.pop())
                if not opstack:
                    raise Exception("il manque une paraenthese")
                opstack.pop()
    while opstack:
        if opstack[-1]=="(":
            raise Exception("il manque une parenthese")
        output.append(opstack.pop())
    return output
        

def tokenize(expression:str)->list[str]:
    tokens=[]
    nombre=""
    for char in expression:
        if char=="":
            continue
        if char.isdigit()or char==".":
            nombre=nombre=char
        else:
            if nombre!="":
                tokens.append(nombre)
                nombre=""
            if char in "+-*/()":
                tokens.append(char)
            else:
                raise  Exception(f"caractere invalide: {char}")
    if nombre!="":
        tokens.append(nombre)
        return tokens
def infixtopostfix(tokens:list[str])->list[str]:





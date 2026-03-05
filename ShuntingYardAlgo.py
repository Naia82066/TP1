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
def evapostfix(tokens:list[str])->float:
    opstack=[]
    for token in tokens:
        if token.replace(".","",1).isdigit():#sinombre
            opstack.append(float(token))
        else:
            if len(opstack)<2:
                raise Exception("expression invalide")
            b=opstack.pop()
            a=opstack.pop()
            if token=="+":
                opstack.append(a+b)
            elif token=="-":
                opstack.append(a-b)
            elif token=="/":
                if b==0:
                    raise Exception("impposible.divisoin apr zero")
                opstack.append(a/b)
            elif token=="*":
                opstack.append(a*b)
    if len(opstack)!=1:
        raise Eexception("expression invalide")
    return opstack[0]

#juste pour dire que j'ai utilisé de l'IA, mais pas pour faire le code a ma 
# place.Je l'ai utilisé pour quelques trucs ou jetais pas trop sur de comment 
# les faire ,comme la partie error dans l'interface ou a des parties du code de shunting yard.
